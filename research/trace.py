"""Read a local, six-volume XHTML edition in spine order. Default output contains only aggregate data."""
import argparse
import csv
import json
import posixpath
import re
import statistics
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from urllib.parse import unquote
from zipfile import ZipFile

VOLUMES = ("魔性不改", "魔子出山", "魔头乱世", "魔君纵横", "魔王雄霸", "魔尊永生")
QUOTE = re.compile("“([^“”]+)”")
# Conservative local attribution. Ambiguous reactions and unattributed turns stay out.
BEFORE = re.compile(r"(?:^|[。！？；，])(?:古月)?方源([^。！？“”：，；]{1,12})[，：]$")
AFTER = re.compile(r"^(?:古月)?方源([^。！？“”：，；]{1,12})(?=[。，！？：；]|$)")
THINK = re.compile("暗想|暗道|心想|心道|腹诽|寻思|暗忖|思量|思忖|心中.*(?:想|道|自语|呢喃|暗叹|喃喃|思索|分析|盘算|推测|计较)")
SAY = re.compile("说道|道$|说$|说着|答复|回应|回[答应]|答道|询问|反问|问$|开口|叫道|大喝|喝令|传音|吩咐|喊[道叫]|高呼|朗声|低语|喃喃|出声|劝说|解释|打断|笑骂|感叹|叹道")
VOICE = ("我", "你", "诸位", "本座", "在下", "仙友", "道友", "呵呵", "哈哈", "哼", "不过", "既然", "若", "何必", "自然", "罢了", "利益", "永生", "大爱")
ACTIONS = {
    "估量": "估算|估量|揣摩|推算|推测|思量|思索|琢磨|斟酌|盘算",
    "收敛": "收敛|不动声色|面无表情|沉默|不语|隐瞒|藏拙",
    "笑": "笑",
    "观察": "观察|打量|目光|扫视|环视|察觉|试探",
    "进退": "撤退|撤离|退走|放弃|舍弃|舍得|逃遁|立即|毫不犹豫",
    "经营": "交易|买卖|经营|谈判|代价|成本|报酬|酬劳|利润|收购",
    "假设": "假使|若是|如果|一旦|假设|倘若|除非",
    "试探": "试探|试验|尝试|求证|验证|虚实|探查|查探",
    "时机": "时机|时限|迟早|时间紧|来不及|拖延|等待|良机|抢先",
    "隐显": "伪装|隐藏|藏拙|示弱|冒充|暴露|掩饰|表面上|不动声色",
    "反制": "反制|反击|反过来|反将|防备|提防|警惕|将计就计|后手|算计",
    "取舍": "得失|代价|舍弃|抉择|牺牲|权衡|放弃|取舍|选择|让利",
    "结盟": "盟约|联盟|联手|联合|结盟|合作|盟友|合约|协议",
    "意外": "没想到|没有料到|出乎|意料之外|败了|失算|失败|低估|高估|大意",
    "心志": "永生|本心|心意|坚持|悔|志向|理想|觉悟|真心|自由",
    "情绪": "感慨|叹息|激动|愉悦|欣喜|悲|敬佩|愤怒|无奈|苦笑|动容|高兴|怅然",
    "起居": "休息|沉睡|吃饭|食物|衣服|洗漱|进食|烤肉|赶路|疗伤|饮酒|饮茶",
    "修行": "修行|修炼|喂养|炼制|演练|练习|修为|温养|练手|磨练",
}
PATTERNS = {k: re.compile(v) for k, v in ACTIONS.items()}


def chapters(epub):
    """Yield volume, local ordinal, printed heading, body paragraphs."""
    with ZipFile(epub) as z:
        if sum(f.file_size for f in z.infolist()) > 256 * 1024 * 1024:
            raise ValueError("EPUB exceeds the size limit for this text edition")
        container = ET.fromstring(z.read("META-INF/container.xml"))
        opf = container.find(".//{*}rootfile").attrib["full-path"]
        package = ET.fromstring(z.read(opf))
        manifest = {e.attrib["id"]: unquote(e.attrib["href"]) for e in package.findall(".//{*}item")}
        seen = set()
        vol = 0
        total = 0
        for item in package.findall(".//{*}spine/{*}itemref"):
            href = manifest[item.attrib["idref"]]
            path = posixpath.normpath(posixpath.join(posixpath.dirname(opf), href))
            if path in seen:
                raise ValueError("Repeated spine entry")
            seen.add(path)
            body = ET.fromstring(z.read(path)).find(".//{*}body")
            heading = body.find(".//{*}h2") if body is not None else None
            if heading is None and body is not None:
                heading = body.find(".//{*}h1")
            title = "".join(heading.itertext()).strip() if heading is not None else ""
            if re.match(r"^第[一二三四五六]卷", title):
                if vol >= 6 or VOLUMES[vol] not in title or (vol and not total):
                    raise ValueError("Unexpected volume order or empty volume")
                vol += 1
                total = 0
            elif re.match(r"^第.{1,12}?[章节]", title):
                paras = ["".join(e.itertext()).strip() for e in body.findall(".//{*}p")]
                if not vol or not any(paras):
                    raise ValueError("Chapter has no volume or text")
                total += 1
                yield vol, total, title, [p for p in paras if p]
            elif vol:
                raise ValueError("Unrecognised page inside the novel")
        if vol != 6 or not total:
            raise ValueError("Expected six volumes with h1/h2 headings")


def attributed(p):
    for q in QUOTE.finditer(p):
        lead = BEFORE.search(p[:q.start()])
        tail = AFTER.search(p[q.end():])
        if lead and tail:
            continue
        cue = lead or tail
        if cue is None:
            continue
        # A following reaction may belong to the listener. Prefer explicit verbs.
        tag = cue[1]
        if THINK.search(tag):
            yield "thought", q[1]
        elif re.search("心中|心头|脑海|心底|心里|心念|念头|知道|听到|听着|听闻|听了|闻言", tag):
            continue
        elif SAY.search(tag) or (lead and p[q.start()-1] == "：" and
                                 re.search("笑|点头|摇头|摆手|冷哼|叹息", tag)):
            yield "speech", q[1]


def syntax(lines):
    return {"end": dict(Counter(s[-1] for s in lines)),
            "breaks": dict(sorted(Counter(len(re.findall("[。！？]+", s)) for s in lines).items())),
            "forms": {w: sum(w in s for s in lines) for w in
                      "却 不过 若是 既然 如此 的确 当然 只是 只要 如何 难道 不妨 了 呢 吧 啊".split()}}


def describe(lines):
    sizes = sorted(map(len, lines))
    result = {"count": len(lines)}
    if lines:
        result.update(syntax=syntax(lines), median=statistics.median(sizes), p90=sizes[(9*len(sizes)-1)//10],
                      questions=sum("？" in s for s in lines),
                      exclamations=sum("！" in s for s in lines),
                      contains={w: sum(w in s for s in lines) for w in VOICE})
    return result


def section_number(title):
    digits = re.match(r"第(.+?)[章节]", title)[1]
    if digits.isdecimal():
        return int(digits)
    value = digit = 0
    for c in digits:
        if c in "十百千":
            value += (digit or 1) * 10 ** ("十百千".index(c) + 1)
            digit = 0
        else:
            digit = "零一二三四五六七八九".index(c)
    return value + digit



FIELDS = ["卷", "节", "序", "段", "字符", "点名", "对白", "心语", *PATTERNS]


def scan(epub, table=False):
    rows, speech, thought, jumps = [], [], [], []
    if table:
        writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
        writer.writerow(FIELDS)
    for vol, index, title, paras in chapters(epub):
        if index == 1:
            rows.append(Counter())
            previous = 0
        number = section_number(title)
        if number != previous + 1:
            jumps.append([vol, previous, number])
        previous = number
        row = Counter(chapters=1, paragraphs=len(paras), characters=sum(map(len, paras)))
        for p in paras:
            if "方源" not in p:
                continue
            row["named"] += 1
            for name, pattern in PATTERNS.items():
                if pattern.search(p):
                    row[name] += 1
            for kind, line in attributed(p):
                row[kind] += 1
                (speech if kind == "speech" else thought).append(line)
        rows[-1].update(row)
        if table:
            writer.writerow([vol, number, index, len(paras), row["characters"], row["named"],
                             row["speech"], row["thought"], *(row[k] for k in PATTERNS)])
    return {"numbering_jumps": jumps, "volumes": dict(zip(VOLUMES, rows)),
            "total": sum(rows, Counter()), "speech": describe(speech), "thought": describe(thought)}


def locate(args):
    path = Path(__file__).resolve().with_name("map.tsv")
    with path.open(encoding="utf-8-sig") as f:
        rows = [r for r in csv.DictReader(f, delimiter="\t")
                if (not args.vol or int(r["卷"]) == args.vol)
                and (not args.section or int(r["节"]) == args.section) and int(r[args.rank])]
    for r in sorted(rows, key=lambda r: -int(r[args.rank]))[:args.limit]:
        print(f'卷{r["卷"]} 节{r["节"]} {args.rank}={r[args.rank]} 点名段={r["点名"]}')
    return len(rows)


def find(args):
    hits = 0
    for vol, _, title, paras in chapters(args.epub):
        if (args.vol and vol != args.vol) or (args.section and section_number(title) != args.section):
            continue
        for i, p in enumerate(paras, 1):
            if (args.para and i != args.para) or (args.find and args.find not in p):
                continue
            if args.kind in PATTERNS and ("方源" not in p or not PATTERNS[args.kind].search(p)):
                continue
            if args.kind in ("speech", "thought") and not any(k == args.kind for k, _ in attributed(p)):
                continue
            hits += 1
            print(f"卷{vol} {title} ¶{i}")
            for j in range(max(1, i-args.around), min(len(paras), i+args.around)+1):
                print(">" if j == i else " ", j, paras[j-1])
            if hits == args.limit:
                return hits
    return hits


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("epub", nargs="?", help="your local EPUB, never uploaded")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--table", action="store_true", help="print anonymous per-section TSV")
    modes.add_argument("--rank", choices=FIELDS[5:], help="rank the bundled map, no book needed")
    parser.add_argument("--vol", type=int, choices=range(1, 7))
    parser.add_argument("--section", type=int, help="printed number within --vol")
    parser.add_argument("--para", type=int, help="paragraph within --section, starting at 1")
    parser.add_argument("--find", help="literal substring in a paragraph")
    parser.add_argument("--kind", choices=["speech", "thought", *PATTERNS])
    parser.add_argument("--around", type=int, choices=range(4), default=0)
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    if not 1 <= args.limit <= 20:
        parser.error("--limit must be 1..20")
    if args.section is not None and (not args.vol or args.section < 1):
        parser.error("--section requires --vol and a positive number")
    if args.para is not None and (not args.section or args.para < 1):
        parser.error("--para requires --section and a positive number")
    filtering = args.find or args.vol or args.kind
    if args.rank:
        if args.epub or args.para or args.find or args.kind or args.around:
            parser.error("--rank uses the bundled map only, optionally with --vol or --section")
        found = locate(args)
    elif not args.epub:
        parser.error("supply a local EPUB or use --rank")
    elif (args.table and filtering) or (args.around and not filtering):
        parser.error("use paragraph filters only for local search")
    elif filtering:
        found = find(args)
    else:
        result = scan(args.epub, args.table)
        if not args.table:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        found = True
    if not found:
        sys.exit("No matching entry. Check the edition and printed numbering.")
