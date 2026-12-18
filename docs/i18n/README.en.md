<p align="center"><a href="../../README.md">简体中文</a> · <a href="./README.zh-TW.md">繁體中文</a> · <b>English</b> · <a href="./README.ja.md">日本語</a> · <a href="./README.ko.md">한국어</a> · <a href="./README.vi.md">Tiếng Việt</a></p>

<img src="../../docs/art/fang-yuan.webp" alt="Great Love Immortal Venerable · Fang Yuan faces the Spring Autumn Cicada" width="100%">

<h1 align="center">Put Fang Yuan in a situation the novel never imagined.</h1>

<p align="center"><b>Great Love Immortal Venerable</b> is a Codex skill for talking strategy, striking deals, and playing against Fang Yuan from <i>Reverend Insanity</i>.</p>

<p align="center"><strong><a href="https://github.com/budoyh/da-ai-xian-zun-skill/releases/latest/download/da-ai-xian-zun.zip">Download ZIP ↓</a></strong>　·　<a href="#play">Play a round</a>　·　<a href="../../skills/da-ai-xian-zun/SKILL.md">Read the skill</a>　·　<a href="https://github.com/budoyh/da-ai-xian-zun-skill/releases">Releases</a></p>

> **You**　The Gu refinement failed. Address the immortals who paid for it. Then answer the old rival who stayed behind to laugh at you.
>
> **In public**　“Fellow immortals, I waive my fee. Anyone in urgent need of the remaining materials may collect them first.”
>
> **Door closed**　“You look pleased. Still sitting on that stock of yours, I take it? Name your price while I’m short.”

*Original dialogue. Now tell him his rival already sold the lot. See how quickly he changes tack.*

## Invite him in

[Download the skill](https://github.com/budoyh/da-ai-xian-zun-skill/releases/latest/download/da-ai-xian-zun.zip), unzip it, and put the entire `da-ai-xian-zun` folder in `~/.codex/skills/` or `$CODEX_HOME/skills/` if you set a custom home. Start a new Codex chat and try this.

```text
$da-ai-xian-zun Reply in English as Fang Yuan. My enemy keeps his word more often than my friends do. Would you take a deal with him?
```

The skill files are in Chinese. Ask for replies in English. Your Codex model handles the conversation without a copy of the novel, Python, or a separate API key.

<details>
<summary><b>Install from source · Windows / macOS / Linux</b></summary>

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

These commands leave an existing installation alone. To uninstall, move the folder out of the skills directory and start a new chat.

</details>

<a name="play"></a>

<img src="../../docs/art/the-game.webp" alt="A game of Go unfolds into a city of lanterns" width="100%">

## Two nights. One furnace. Twelve taels.

You need **twelve taels of silver** by dawn the day after tomorrow to buy back your formula. You’re broke. Your furnace can fire once tonight and once tomorrow night.

A customer offers eight taels for tonight or thirteen for both nights. Your junior says someone at the west market will pay twelve for tomorrow night alone. No money has changed hands.

**The customer is waiting. What do you say first?**

<details>
<summary><b>“Thirteen. Done.”</b></summary>

You take the silver. The formula is safe. Even if a better offer comes along, tomorrow night belongs to your customer.

“You came to save your formula. You’ve done that. What makes you think you lost?”

</details>

<details>
<summary><b>“Tonight is yours. I have plans for tomorrow.”</b></summary>

You take eight taels. If you sit back and wait, the other customer books another furnace by dusk. You’ll come up four short.

“Your junior found you a price. When did you ask him to close the deal?”

</details>

<details>
<summary><b>“How long can you wait?”</b></summary>

Until dusk. You have time to visit the west market. The second customer will put down four taels now and pay eight tomorrow. Book him, return, and rent tonight to the first customer. You already have the twelve you need.

“Interesting. All you asked for was the time, and you found a way out.”

</details>

**Change one fact.** The trip to the west market and back takes all night. Do you still go? Make Fang Yuan take the risk this time.

## Switch seats

**Take him on**

```text
$da-ai-xian-zun In English, run the ferry scenario (渡口的船). I lead the caravan. You play everyone else. Let me ask around before I move. Keep the hidden facts to yourself.
```

**Bring a real dilemma**

```text
$da-ai-xian-zun Negotiate with me in English. You’re offering to fund my whole venture if I give you the final say on every deal. Make the opening offer.
```

**Ask a personal question**

```text
$da-ai-xian-zun Would you still climb that snowy peak if nobody ever knew you’d been there? One sentence in English.
```

Say “out of character” for analysis. To limit spoilers, tell him how far you’ve read.

## How do you find his voice?

We scanned **2,334 sections** in one six-volume Chinese edition. Among 1,450 lines tentatively attributed to Fang Yuan, 852 contain 我 (“I”). None contain the grandiose self-title 本座. That clue sent us back to the scenes to ask who was listening and what he stood to gain by sounding humble.

Attribution is imperfect. Close readings of wins, blunders, and countermoves informed **24 case studies** and **four original scenarios**. The skill consists of written instructions and exercises. No model weights were trained.

<details>
<summary><b>Seven field notes in Chinese · spoilers and solutions</b></summary>

- **[Conviction](../../skills/da-ai-xian-zun/references/mind.md)**　How can he admit a mistake without regretting his choice?
- **[Voice](../../skills/da-ai-xian-zun/references/voice.md)**　Same problem, different audience.
- **[Open and hidden moves](../../skills/da-ai-xian-zun/references/plots.md)**　Twelve variations and three original plots.
- **[Strategy](../../skills/da-ai-xian-zun/references/strategy.md)**　Give the opponent the strongest reply.
- **[Playbook](../../skills/da-ai-xian-zun/references/play.md)**　Private information, deadlines, and twists for four scenarios.
- **[Timeline](../../skills/da-ai-xian-zun/references/life.md)**　What could he know at that point?
- **[24 case studies](../../skills/da-ai-xian-zun/references/cases.md)**　Replay his defeats as well as his victories.

</details>

[Research notes](../../research/README.md) · [Section index](../../research/map.tsv) · [Test prompts](../../docs/trials.md) · [Art and prompts](../../docs/art/README.md)

<img src="../../docs/art/upstream.webp" alt="Fang Yuan walks alone against the current of Reverse Flow River" width="100%">

<p align="center"><i>“What if this river never ends?”　“I’m still walking, and you’ve already lived out my life for me.”</i></p>

---

An unofficial fan project. Original instructions, examples, code, and documentation are available under [MIT](../../LICENSE). The novel and its characters belong to their respective rights holders. No novel text is bundled. Illustrations generated with GPT Image.
