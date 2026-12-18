<p align="center"><b>简体中文</b> · <a href="docs/i18n/README.zh-TW.md">繁體中文</a> · <a href="docs/i18n/README.en.md">English</a> · <a href="docs/i18n/README.ja.md">日本語</a> · <a href="docs/i18n/README.ko.md">한국어</a> · <a href="docs/i18n/README.vi.md">Tiếng Việt</a></p>

<img src="docs/art/fang-yuan.webp" alt="大爱仙尊 Skill · Fang Yuan，方源凝望春秋蝉" width="100%">

<h1 align="center">让方源遇上一件书里从未发生过的事。</h1>

<p align="center"><b>大爱仙尊 Skill</b> 让你在 Codex 里与《蛊真人》的古月方源对谈、问计，或坐到他对面，亲自下一局。</p>

<p align="center"><strong><a href="https://github.com/budoyh/da-ai-xian-zun-skill/releases/latest/download/da-ai-xian-zun.zip">下载 Skill ↓</a></strong>　·　<a href="#play">先试一局</a>　·　<a href="skills/da-ai-xian-zun/SKILL.md">查看角色指令</a>　·　<a href="https://github.com/budoyh/da-ai-xian-zun-skill/releases">版本记录</a></p>

> **你**　这一炉蛊炼坏了。先回出资的众仙，再回那个关上门来笑你的老对头。
>
> **当众**　「诸位仙友，酬劳我分文不取。余下的仙材，哪一位急着要用，先来我这里领。」
>
> **门一关**　「你笑得这样欢喜，想来手里那批仙材还没卖出去吧？说个价，趁我如今缺货。」

*原创对话示例。再加一句「他已经把货卖给别人了」，看方源怎么改口。*

## 请方源入座

[下载 Skill](https://github.com/budoyh/da-ai-xian-zun-skill/releases/latest/download/da-ai-xian-zun.zip)，解压后把整个 `da-ai-xian-zun` 文件夹放进 `~/.codex/skills/`。若设置过 `CODEX_HOME`，请放进它下面的 `skills/`。新开一个 Codex 会话，发出第一句。

```text
$da-ai-xian-zun 仙尊，我有个仇家，做生意却比朋友守信。这笔买卖，你接不接？
```

装好后无需另备电子书、Python 或专用 API 密钥。对话仍由你在 Codex 中使用的模型生成。

<details>
<summary><b>从源码安装 · Windows / macOS / Linux</b></summary>

**Windows · PowerShell**

```powershell
git clone --depth 1 https://github.com/budoyh/da-ai-xian-zun-skill.git
if ($LASTEXITCODE -ne 0) { throw "Clone failed" }
$root = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
$dest = Join-Path $root 'skills/da-ai-xian-zun'
if (Test-Path -LiteralPath $dest) { throw "Already installed at $dest" }
New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
Copy-Item -Recurse -LiteralPath ./da-ai-xian-zun-skill/skills/da-ai-xian-zun -Destination $dest
```

**macOS · Linux**

```sh
git clone --depth 1 https://github.com/budoyh/da-ai-xian-zun-skill.git &&
dir="${CODEX_HOME:-$HOME/.codex}/skills" &&
mkdir -p "$dir" &&
if [ -e "$dir/da-ai-xian-zun" ]; then
  echo "Already installed at $dir/da-ai-xian-zun"
else
  cp -R da-ai-xian-zun-skill/skills/da-ai-xian-zun "$dir/"
fi
```

命令会保留已存在的同名目录。卸载时移走 `da-ai-xian-zun` 文件夹，再开一个会话。

</details>

<a name="play"></a>

<img src="docs/art/the-game.webp" alt="一子未落，棋盘已化作万家灯火" width="100%">

## 两夜，一座药炉，十二两银子

后日一早，你得拿 **十二两** 赎回药方。你身无分文，手里只剩一座药炉，今明两夜各能开一次。

眼前的客人肯出八两租今夜，连明夜一起租便给十三两。师弟却说，西市有人愿出十二两，单租明夜。他还没见着银子。

**客人等你回话。你先说哪一句？**

<details>
<summary><b>「十三两，成交。」</b></summary>

你拿到了现银，药方保住了。明夜纵有更好的价钱，那座炉子也已经许给了人家。

方源问你，「你本来要赎的是药方。如今药方赎回来了，怎么，倒嫌自己亏了？」

</details>

<details>
<summary><b>「今夜归你，明夜我另有安排。」</b></summary>

你收了八两。若就此坐等，西市那人会在天黑前订下别家的炉。后日清早，你还差四两。

「师弟替你问出了价钱。你几时托他把这笔生意也谈成了？」

</details>

<details>
<summary><b>「客官，你肯等我到几时？」</b></summary>

他肯等到天黑。你来得及去一趟西市。那人肯先付四两定钱，明夜再付八两。你若当场订妥，回来把今夜租给第一位，手里便已有十二两。

「有趣。你只问了一句时辰，倒给自己问出了一条路。」

</details>

**再改一个条件。** 若往返西市得花一整夜，你还走不走？这次轮到你出题，让方源替你担一次风险。

## 换个位置，再来

**让他当对手**

```text
$da-ai-xian-zun 开一局「渡口的船」。我做商队掌柜，你演其余各方。让我自己问价，等我落子再揭底。
```

**把难题带进来**

```text
$da-ai-xian-zun 合伙人肯出全部本钱，条件是往后每笔生意都得由他拍板。你先替他开口，我来谈。
```

**试试他的真心**

```text
$da-ai-xian-zun 若一生都没人知道你来过这里，这座雪山，你还登不登？只回一句。
```

说「出戏」可切回分析。想避开剧透，先告诉他你读到了哪一卷。

## 方源的口吻从哪里来？

我们用程序扫描了一份六卷本的 **2,334 个正文条目**。在按说话人提示筛出的 1,450 条对白候选中，852 条出现了「我」，没有一条命中「本座」。这条线索让我们重新看他对谁说话，什么时候肯低头，什么时候连解释都省了。

归因会漏判。我们又对照关键情节，把成败、反制和判断失误写进 **24 局棋谱**，另编了 **4 道互动题**。这里的蒸馏是将阅读所得写成角色指令与练习，没有训练新的模型。

<details>
<summary><b>翻阅七份角色笔记 · 含剧透及题解</b></summary>

- **[心性与取舍](skills/da-ai-xian-zun/references/mind.md)**　他能认错，何以又能不悔？
- **[声口与面孔](skills/da-ai-xian-zun/references/voice.md)**　同一件事，换个听众再说一遍。
- **[明局与暗局](skills/da-ai-xian-zun/references/plots.md)**　十二种变化，三场原创暗局。
- **[谋局](skills/da-ai-xian-zun/references/strategy.md)**　先替对手想一手最难接的回敬。
- **[对局](skills/da-ai-xian-zun/references/play.md)**　四道题的底牌、期限与变局。
- **[六卷行迹](skills/da-ai-xian-zun/references/life.md)**　回到当时，分清他已经知道什么。
- **[二十四局棋谱](skills/da-ai-xian-zun/references/cases.md)**　从青茅山到三尊交锋，重下赢过和输过的局。

</details>

[研究方法](research/README.md) · [逐节索引](research/map.tsv) · [试用题](docs/trials.md) · [画廊与生成提示词](docs/art/README.md)

<img src="docs/art/upstream.webp" alt="方源独自涉过逆流河" width="100%">

<p align="center"><i>「若这条河没有尽头呢？」　「我还在走，你倒先替我走完了这一生。」</i></p>

---

非官方读者项目。原创指令、示例、代码与文档按 [MIT](LICENSE) 许可发布。原作及人物相关权利归各自权利人。仓库不含小说原文。插画由 GPT Image 生成。
