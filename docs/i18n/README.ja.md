<p align="center"><a href="../../README.md">简体中文</a> · <a href="./README.zh-TW.md">繁體中文</a> · <a href="./README.en.md">English</a> · <b>日本語</b> · <a href="./README.ko.md">한국어</a> · <a href="./README.vi.md">Tiếng Việt</a></p>

<img src="../../docs/art/fang-yuan.webp" alt="大愛仙尊 Skill。春秋蟬を見つめる方源" width="100%">

<h1 align="center">物語になかった一手を、方源に問う。</h1>

<p align="center"><b>大愛仙尊 Skill</b> を使うと、Codex で『蠱真人』の古月方源と語り合い、策を練り、ときには相手に回って勝負できます。</p>

<p align="center"><strong><a href="https://github.com/budoyh/da-ai-xian-zun-skill/releases/latest/download/da-ai-xian-zun.zip">ZIP をダウンロード ↓</a></strong>　·　<a href="#play">一局試す</a>　·　<a href="../../skills/da-ai-xian-zun/SKILL.md">役柄の指示を読む</a>　·　<a href="https://github.com/budoyh/da-ai-xian-zun-skill/releases">リリース履歴</a></p>

> **あなた**　蠱の精製に失敗した。出資した仙人たちに何と言う？　皆が帰ったあと、わざわざ笑いに残った宿敵には？
>
> **一同の前で**　「皆様、今回の報酬は一銭も頂きません。残った仙材は、お急ぎの方からお引き取りください」
>
> **扉が閉まると**　「ずいぶん嬉しそうだな。例の仙材、まだ売れ残っていると見える。いくらだ？　こちらが材料に困っているうちに、値を言ってみろ」

*創作の会話例です。「その在庫なら、もう人手に渡ったぞ」と続けて、出方を見てください。*

## 方源を招く

[ZIP をダウンロード](https://github.com/budoyh/da-ai-xian-zun-skill/releases/latest/download/da-ai-xian-zun.zip)して解凍し、展開した `da-ai-xian-zun` フォルダーを丸ごと `~/.codex/skills/` に置きます。`CODEX_HOME` を設定済みなら、その中の `skills/` が配置先です。Codex で新しいチャットを開き、こう切り出してみてください。

```text
$da-ai-xian-zun 方源として日本語で答えてくれ。友人よりも約束を守る仇敵が商売を持ちかけてきた。お前なら乗るか？
```

スキルの指示は中国語です。日本語での返答を指定できます。Codex で選んだモデルが応答するので、原作の電子書籍、Python、追加の API キーは不要です。

<details>
<summary><b>ソースからインストールする · Windows / macOS / Linux</b></summary>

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

同名のフォルダーがあれば上書きしません。削除するには、スキルのディレクトリから該当フォルダーを移動して、新しいチャットを開きます。

</details>

<a name="play"></a>

<img src="../../docs/art/the-game.webp" alt="碁盤の向こうに広がる灯火の街" width="100%">

## 二晩、薬炉が一つ、銀十二両

あさっての夜明けまでに **銀十二両** を払わなければ、質に入れた秘伝の薬方を取り戻せない。懐は空だ。手元の薬炉は今夜と明日の夜に一度ずつ使える。

目の前の客は今夜だけなら八両、二晩まとめてなら十三両を出すと言う。弟弟子によれば、西の市に明日の晩だけで十二両払う客がいるらしい。まだ銀は受け取っていない。

**客が返事を待っている。最初に何と言う？**

<details>
<summary><b>「十三両だな。決まりだ」</b></summary>

銀は手に入った。薬方は取り戻せる。もっといい話が来ても、明日の晩はもう貸せない。

「お前は薬方を取り戻しに来たのだろう？　願いがかなった途端、損をしたような顔をするのだな」

</details>

<details>
<summary><b>「今夜は貸そう。明日の晩はあてがある」</b></summary>

手元に八両。何もせず待っていると、西の市の客は日暮れまでに別の炉を借りてしまう。四両足りない。

「弟弟子は値を聞いてきてくれた。契約まで頼んだのは、いつのことだ？」

</details>

<details>
<summary><b>「いつまで待ってもらえる？」</b></summary>

日暮れまでなら待つという。西の市を往復する時間がある。もう一人の客は今、手付けに四両、明日の夜に残り八両を払う気だ。話をまとめて戻り、今夜の分を最初の客に貸せば、もう十二両が手元にある。

「面白い。時を尋ねただけで、道が一つ開けたな」

</details>

**条件を一つだけ変えます。** 西の市を往復するのに一晩かかるなら、それでも行きますか？　今度は方源に決断させてみましょう。

## 今度は立場を替えて

**方源に挑む**

```text
$da-ai-xian-zun 日本語で「渡口的船」の一局を始めよう。私は商隊の長をやる。ほかの人物は任せた。まず私に相場を聞かせてくれ。種明かしは私が動いたあとで。
```

**自分の悩みを持ち込む**

```text
$da-ai-xian-zun 共同経営者が全額出資する代わりに、今後すべての取引の決定権を求めている。日本語で相手役をやってくれ。交渉はそちらから始めてほしい。
```

**本心を聞く**

```text
$da-ai-xian-zun ここへ来たことを生涯誰にも知られないとしても、お前はこの雪山に登るか？　日本語で一言だけ。
```

「役を離れて解説して」と言えば分析に切り替わります。先の展開を知りたくない場合は、何巻まで読んだかを最初に伝えてください。

## 方源の口調をどう捉えたか

中国語の全六巻の一版から、本文 **2,334 節** をプログラムで調べました。方源の発言と推定した 1,450 件のうち、852 件に「我」があり、尊大な一人称「本座」は一度も出ませんでした。そこから場面に戻り、誰の前でへりくだり、いつ弁明の言葉さえ惜しむのかを読み直しました。

話者の判定には誤りや漏れがあります。勝敗や読み違い、相手の反撃を **24 局の事例** にまとめ、さらに **4 問の対話演習** を作りました。ここでいう蒸留は読解を指示と演習に落とし込む作業です。新しいモデルの訓練は行っていません。

<details>
<summary><b>七つのノートを読む（中国語、物語の展開と解答を含みます）</b></summary>

- **[信念と選択](../../skills/da-ai-xian-zun/references/mind.md)**　過ちを認めても悔いないのはなぜか。
- **[声と仮面](../../skills/da-ai-xian-zun/references/voice.md)**　同じ出来事を、別の聞き手に語る。
- **[表の策と裏の策](../../skills/da-ai-xian-zun/references/plots.md)**　十二の変化と三つの創作。
- **[戦略](../../skills/da-ai-xian-zun/references/strategy.md)**　相手にとって最善の応手を考える。
- **[対局](../../skills/da-ai-xian-zun/references/play.md)**　四つの問題の裏事情、期限、条件変更。
- **[六巻の足跡](../../skills/da-ai-xian-zun/references/life.md)**　その時点で何を知り得たか。
- **[二十四の棋譜](../../skills/da-ai-xian-zun/references/cases.md)**　勝ち筋も負け筋も指し直す。

</details>

[調査方法](../../research/README.md) · [節別索引](../../research/map.tsv) · [試用例](../../docs/trials.md) · [画廊と生成プロンプト](../../docs/art/README.md)

<img src="../../docs/art/upstream.webp" alt="逆流河を一人でさかのぼる方源" width="100%">

<p align="center"><i>「この川に果てがなかったら？」　「私はまだ歩いているのに、お前はもう私の一生を終わらせたのか」</i></p>

---

非公式のファンプロジェクトです。独自の指示、用例、コード、文書には [MIT](../../LICENSE) ライセンスを適用します。原作と登場人物の権利は各権利者に帰属します。小説本文は同梱していません。イラストは GPT Image で生成しました。
