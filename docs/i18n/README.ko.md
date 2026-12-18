<p align="center"><a href="../../README.md">简体中文</a> · <a href="./README.zh-TW.md">繁體中文</a> · <a href="./README.en.md">English</a> · <a href="./README.ja.md">日本語</a> · <b>한국어</b> · <a href="./README.vi.md">Tiếng Việt</a></p>

<img src="../../docs/art/fang-yuan.webp" alt="대애선존 Skill, 춘추선을 바라보는 방원" width="100%">

<h1 align="center">소설에 없던 한 수를 방원에게 묻다</h1>

<p align="center"><b>대애선존 Skill</b>로 Codex에서 《고진인》(蠱真人)의 고월방원과 속내를 털어놓고, 계책을 짜고, 때로는 적수가 되어 한 판 겨뤄 보세요.</p>

<p align="center"><strong><a href="https://github.com/budoyh/da-ai-xian-zun-skill/releases/latest/download/da-ai-xian-zun.zip">ZIP 다운로드 ↓</a></strong>　·　<a href="#play">한 판 해 보기</a>　·　<a href="../../skills/da-ai-xian-zun/SKILL.md">캐릭터 지침</a>　·　<a href="https://github.com/budoyh/da-ai-xian-zun-skill/releases">릴리스 기록</a></p>

> **나**　고를 제련하다 실패했다. 돈을 댄 선인들 앞에서 뭐라고 하겠나? 비웃으려고 혼자 남은 숙적한테는?
>
> **사람들 앞에서**　“여러분, 이번 보수는 한 푼도 받지 않겠습니다. 남은 재료는 급히 쓸 일이 있는 분부터 찾아가시지요.”
>
> **문이 닫히자**　“그리 기뻐하는 걸 보니 자네 물건이 여태 안 팔렸나 보군. 얼마면 되나? 내가 재료가 궁할 때 얼른 불러 보게.”

*새로 쓴 대화입니다. “그 물건은 벌써 다른 사람에게 팔았다네”라고 덧붙이면 방원은 어떻게 나올까요?*

## 방원을 불러내기

[ZIP 다운로드](https://github.com/budoyh/da-ai-xian-zun-skill/releases/latest/download/da-ai-xian-zun.zip) 링크로 파일을 받아 압축을 푼 다음 `da-ai-xian-zun` 폴더를 통째로 `~/.codex/skills/`에 넣으세요. `CODEX_HOME`을 따로 지정했다면 그 아래의 `skills/`에 넣으면 됩니다. Codex에서 새 대화를 열고 첫 질문을 건네 보세요.

```text
$da-ai-xian-zun 방원이 되어 한국어로 대답해 줘. 내 원수는 친구들보다 약속을 더 잘 지킨다네. 그자가 거래를 청하면 자네는 받겠나?
```

스킬 지침은 중국어로 작성했습니다. 한국어로 답해 달라고 요청할 수 있습니다. 사용 중인 Codex 모델이 대화를 생성하며 소설 전자책, Python, 별도 API 키는 필요 없습니다.

<details>
<summary><b>소스에서 설치하기 · Windows / macOS / Linux</b></summary>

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

같은 이름의 폴더가 있으면 덮어쓰지 않습니다. 제거하려면 해당 폴더를 스킬 디렉터리 밖으로 옮기고 새 대화를 여세요.

</details>

<a name="play"></a>

<img src="../../docs/art/the-game.webp" alt="바둑판 너머로 등불이 켜진 도시가 펼쳐진다" width="100%">

## 이틀 밤, 약로 하나, 은 열두 냥

모레 동틀 때까지 **은 열두 냥**을 마련해야 맡겨 둔 약방문을 되찾을 수 있다. 수중에 돈 한 푼 없다. 약로는 오늘 밤과 내일 밤에 한 번씩 쓸 수 있다.

눈앞의 손님은 하룻밤에 여덟 냥, 이틀 밤을 다 빌리면 열세 냥을 주겠다고 한다. 사제의 말로는 서쪽 저자에 내일 밤만 빌리는 데 열두 냥을 낼 사람이 있다고 한다. 아직 돈은 받지 못했다.

**손님이 대답을 기다린다. 첫마디를 어떻게 꺼낼까?**

<details>
<summary><b>“열세 냥에 합시다.”</b></summary>

은을 손에 쥐었다. 약방문은 되찾을 수 있다. 내일 누가 더 쳐 주더라도 약로는 이미 남에게 빌려주기로 했다.

“약방문을 되찾으려던 게 아니었나? 뜻대로 됐는데 어째 손해라도 본 표정이군.”

</details>

<details>
<summary><b>“오늘 밤만 빌려드리죠. 내일은 따로 쓸 데가 있습니다.”</b></summary>

여덟 냥을 받았다. 그대로 기다리면 해가 지기 전에 서쪽 저자의 손님은 다른 약로를 빌려 버린다. 네 냥이 모자란다.

“사제가 값을 알아봐 주긴 했지. 거래까지 성사시켜 달라고 언제 부탁했나?”

</details>

<details>
<summary><b>“손님, 언제까지 기다려 주시겠습니까?”</b></summary>

해 질 때까지 기다려 준다니 저자에 다녀올 시간이 있다. 두 번째 손님은 지금 계약금 네 냥을 주고 내일 밤에 나머지 여덟 냥을 치르겠다고 한다. 거래를 맺고 돌아와 오늘 밤을 첫 손님에게 빌려주면 벌써 열두 냥이다.

“재미있군. 때를 물었을 뿐인데 길이 하나 열렸어.”

</details>

**조건을 하나만 바꿔 보세요.** 서쪽 저자에 다녀오는 데 꼬박 하룻밤이 걸려도 가겠습니까? 이번에는 방원이 위험을 감수하고 결정할 차례입니다.

## 자리를 바꿔서 한 판 더

**상대로 맞서기**

```text
$da-ai-xian-zun 한국어로 나루터의 배(渡口的船) 문제를 내 줘. 나는 상단의 우두머리, 나머지는 네가 맡아. 내가 직접 값을 묻고 한 수 둔 다음에 속사정을 밝혀 줘.
```

**내 고민으로 협상하기**

```text
$da-ai-xian-zun 동업자가 밑천을 전부 대는 대신 앞으로 모든 거래에서 최종 결정권을 달라고 해. 네가 그 사람 역을 맡아서 한국어로 먼저 제안해 봐.
```

**속마음 묻기**

```text
$da-ai-xian-zun 자네가 여기 왔다는 걸 평생 아무도 모른다 해도 이 설산을 오르겠나? 한국어로 한마디만 해 주게.
```

“역할에서 나와서 분석해 줘”라고 하면 해설로 넘어갑니다. 스포일러를 피하려면 몇 권까지 읽었는지 먼저 알려 주세요.

## 방원의 말투를 어떻게 찾았나

중국어 전 6권 판본 하나에서 본문 **2,334개 절**을 프로그램으로 분석했습니다. 방원의 대사로 추정한 1,450건 중 852건에 ‘我’가 쓰였고, 자신을 높여 부르는 ‘本座’는 한 번도 나오지 않았습니다. 이 단서를 따라 장면을 다시 읽으며 누구 앞에서 몸을 낮추고 언제는 변명조차 아끼는지 살폈습니다.

화자 추정에는 오류와 누락이 있습니다. 승패와 오판, 상대의 반격을 **기보 24편**으로 정리하고 **대화형 연습 문제 4개**를 새로 만들었습니다. 여기서 증류는 독해한 내용을 지침과 연습 문제로 정리했다는 뜻입니다. 새 모델을 훈련하지 않았습니다.

<details>
<summary><b>캐릭터 노트 일곱 편 보기 · 중국어, 스포일러와 해설 포함</b></summary>

- **[심성과 선택](../../skills/da-ai-xian-zun/references/mind.md)**　잘못을 인정해도 후회하지 않는 까닭.
- **[말투와 가면](../../skills/da-ai-xian-zun/references/voice.md)**　듣는 사람이 달라지면 같은 사건을 어떻게 말할까.
- **[드러난 수와 숨은 수](../../skills/da-ai-xian-zun/references/plots.md)**　열두 가지 변형과 세 편의 창작.
- **[판 읽기](../../skills/da-ai-xian-zun/references/strategy.md)**　상대가 둘 수 있는 가장 까다로운 수를 먼저 생각한다.
- **[대국](../../skills/da-ai-xian-zun/references/play.md)**　네 문제의 숨은 조건과 시한, 변수.
- **[여섯 권의 행적](../../skills/da-ai-xian-zun/references/life.md)**　그 시점에 알고 있던 정보.
- **[스물네 편의 기보](../../skills/da-ai-xian-zun/references/cases.md)**　이긴 판도 진 판도 다시 둔다.

</details>

[연구 방법](../../research/README.md) · [절별 색인](../../research/map.tsv) · [시험 질문](../../docs/trials.md) · [그림과 생성 프롬프트](../../docs/art/README.md)

<img src="../../docs/art/upstream.webp" alt="역류하를 홀로 거슬러 오르는 방원" width="100%">

<p align="center"><i>“이 강에 끝이 없다면?”　“나는 아직 걷고 있는데, 자네는 벌써 내 평생을 대신 살아 버렸군.”</i></p>

---

비공식 팬 프로젝트입니다. 직접 작성한 지침, 예시, 코드, 문서에는 [MIT](../../LICENSE) 라이선스가 적용됩니다. 원작과 등장인물의 권리는 각 권리자에게 있습니다. 소설 본문은 포함하지 않습니다. 삽화는 GPT Image로 생성했습니다.
