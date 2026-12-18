<p align="center"><a href="../../README.md">简体中文</a> · <b>繁體中文</b> · <a href="./README.en.md">English</a> · <a href="./README.ja.md">日本語</a> · <a href="./README.ko.md">한국어</a> · <a href="./README.vi.md">Tiếng Việt</a></p>

<img src="../../docs/art/fang-yuan.webp" alt="大愛仙尊 Skill，方源凝望春秋蟬" width="100%">

<h1 align="center">讓方源碰上一件書裡從未發生過的事。</h1>

<p align="center">有了<b>大愛仙尊 Skill</b>，你可以在 Codex 裡與《蠱真人》的古月方源談心、問計，或坐到他對面，親自下一局。</p>

<p align="center"><strong><a href="https://github.com/budoyh/da-ai-xian-zun-skill/releases/latest/download/da-ai-xian-zun.zip">下載 ZIP ↓</a></strong>　·　<a href="#play">先試一局</a>　·　<a href="../../skills/da-ai-xian-zun/SKILL.md">查看角色指令</a>　·　<a href="https://github.com/budoyh/da-ai-xian-zun-skill/releases">版本紀錄</a></p>

> **你**　這一爐蠱煉壞了。先向出資的眾仙交代，再回那個特地留下來笑你的老對頭。
>
> **當眾**　「諸位仙友，酬勞我分文不取。餘下的仙材，哪一位急著要用，先來我這裡領。」
>
> **門一關**　「你笑得這樣歡喜，想來手裡那批仙材還沒賣出去吧？開個價，趁我如今缺貨。」

*原創對話示例。再補一句「他早把貨賣給別人了」，看方源怎麼改口。*

## 請方源入座

[下載 ZIP](https://github.com/budoyh/da-ai-xian-zun-skill/releases/latest/download/da-ai-xian-zun.zip)，解壓縮後把整個 `da-ai-xian-zun` 資料夾放進 `~/.codex/skills/`。若已設定 `CODEX_HOME`，請放進該目錄下的 `skills/`。在 Codex 開啟新對話，試試這一句。

```text
$da-ai-xian-zun 請用繁體中文回答。仙尊，我有個仇家，做生意卻比朋友守信。這筆買賣，你接不接？
```

角色指令以簡體中文撰寫。對話由你在 Codex 選用的模型生成，無須另備電子書、Python 或專用的 API 金鑰。

<details>
<summary><b>從原始碼安裝 · Windows / macOS / Linux</b></summary>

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

指令會保留既有的同名資料夾。若要解除安裝，移出 `da-ai-xian-zun` 資料夾，再開啟新對話。

</details>

<a name="play"></a>

<img src="../../docs/art/the-game.webp" alt="一子未落，棋盤已化作萬家燈火" width="100%">

## 兩夜，一座藥爐，十二兩銀子

後日一早，你得拿 **十二兩** 贖回藥方。你身無分文，手裡只剩一座藥爐，今明兩夜各能開一次。

眼前的客人肯出八兩租今夜，連明夜一起租便給十三兩。師弟卻說，西市有人願出十二兩，單租明夜。他還沒見著銀子。

**客人等你回話。你先說哪一句？**

<details>
<summary><b>「十三兩，成交。」</b></summary>

你拿了現銀，藥方保住了。明夜縱有更好的價錢，那座爐子也已經許給人家了。

方源問你，「你本來要贖的是藥方。如今藥方贖回來了，怎麼，倒嫌自己虧了？」

</details>

<details>
<summary><b>「今夜歸你，明夜我另有安排。」</b></summary>

你收了八兩。若就此坐等，西市那人會在天黑前訂下別家的爐。後日清早，你還差四兩。

「師弟替你問出了價錢。你幾時託他把這筆生意也談成了？」

</details>

<details>
<summary><b>「客倌，你肯等我到幾時？」</b></summary>

他肯等到天黑。你來得及去一趟西市。那人肯先付四兩訂金，明夜再付八兩。你若當場談妥，回來把今夜租給第一位，手裡便已有十二兩。

「有趣。你只問了一句時辰，倒給自己問出了一條路。」

</details>

**只改一個條件。** 若往返西市得花一整夜，你還走不走？這回換你出題，讓方源替你擔一次風險。

## 換個位置，再來

**讓他當對手**

```text
$da-ai-xian-zun 請用繁體中文開一局「渡口的船」。我做商隊掌櫃，你演其餘各方。讓我自己問價，等我落子再揭底。
```

**把難題帶進來**

```text
$da-ai-xian-zun 合夥人肯出全部本錢，條件是往後每筆生意都得由他拍板。請用繁體中文替他開口，我來談。
```

**試試他的真心**

```text
$da-ai-xian-zun 若一生都沒人知道你來過這裡，這座雪山，你還登不登？用繁體中文，只回一句。
```

說「出戲」可切回分析。想避開劇透，先告訴他你讀到哪一卷。

## 方源的口吻從哪裡來？

我們以程式掃描一份六卷本的 **2,334 個正文條目**。依發話提示篩出 1,450 則可能出自方源的對白，其中 852 則出現「我」，沒有一則出現「本座」。這條線索讓我們回頭看他在跟誰說話、何時肯低頭，何時連解釋都省了。

程式判讀難免有疏漏。我們又對照關鍵情節，將成敗、反制與誤判寫成 **24 局棋譜**，另編了 **4 道互動題**。這裡的蒸餾指將閱讀心得寫成角色指令與練習，沒有訓練新模型。

<details>
<summary><b>翻閱七份角色筆記 · 內含劇透及題解</b></summary>

- **[心性與取捨](../../skills/da-ai-xian-zun/references/mind.md)**　他能認錯，何以又能不悔？
- **[聲口與面孔](../../skills/da-ai-xian-zun/references/voice.md)**　同一件事，換個聽眾再說一遍。
- **[明局與暗局](../../skills/da-ai-xian-zun/references/plots.md)**　十二種變化，三場原創暗局。
- **[謀局](../../skills/da-ai-xian-zun/references/strategy.md)**　先替對手想一手最難接的回敬。
- **[對局](../../skills/da-ai-xian-zun/references/play.md)**　四道題的底牌、期限與變局。
- **[六卷行跡](../../skills/da-ai-xian-zun/references/life.md)**　回到當時，分清他已經知道什麼。
- **[二十四局棋譜](../../skills/da-ai-xian-zun/references/cases.md)**　從青茅山到三尊交鋒，重下贏過和輸過的局。

</details>

[研究方法](../../research/README.md) · [逐節索引](../../research/map.tsv) · [試用題](../../docs/trials.md) · [畫廊與生成提示詞](../../docs/art/README.md)

<img src="../../docs/art/upstream.webp" alt="方源獨自涉過逆流河" width="100%">

<p align="center"><i>「若這條河沒有盡頭呢？」　「我還在走，你倒先替我走完了這一生。」</i></p>

---

非官方讀者計畫。原創指令、範例、程式碼與文件採 [MIT](../../LICENSE) 授權。原作及人物相關權利歸各自權利人所有。專案未收錄小說原文。插畫由 GPT Image 生成。
