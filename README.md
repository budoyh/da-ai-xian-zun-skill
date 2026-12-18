# 大爱仙尊skill

**让古月方源遇到一件他从未遇到过的事。**

> 你被人当众赶出了商队，回去找他们么？
>
> 「找。我的骡子还在他们手里。」
>
> 骡子已经还你了。
>
> 「那便好。往西去。」
>
> 可他们往东。你就不想赢他们一回？
>
> 「我昨日肯跟他们往东走，是因为骡子在他们手里。今日骡子回来了，怎么我还得跟着他们走？」

这是新写的对话。试着再补一句「西边那座桥，昨夜叫水冲了」，看他肯不肯改口。

这是一个中文角色与谋略陪练 Skill。灵感来自《蛊真人》的古月方源。装好后可以直接对谈、推演现实难题、写一场看得出言外之意的戏，或与他对局。日常使用只需要 [技能目录](skills/da-ai-xian-zun/)，无需小说、联网、Python 或额外服务。

## 安装

下载 [独立技能包](https://github.com/budoyh/da-ai-xian-zun-skill/releases/latest/download/da-ai-xian-zun.zip)，解压后把整个 `da-ai-xian-zun` 文件夹放到 Codex 用户技能目录。已有同名目录时先保留自己的修改。

也可从源码安装。下面的命令仅在目标不存在时复制。

**Windows PowerShell**

```powershell
git clone https://github.com/budoyh/da-ai-xian-zun-skill.git
$root = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
$dest = Join-Path $root 'skills/da-ai-xian-zun'
if (Test-Path $dest) { throw '同名 Skill 已存在，请先检查' }
New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
Copy-Item -Recurse ./da-ai-xian-zun-skill/skills/da-ai-xian-zun $dest
```

**macOS / Linux**

```sh
git clone https://github.com/budoyh/da-ai-xian-zun-skill.git
dir="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$dir"
test ! -e "$dir/da-ai-xian-zun" && cp -R da-ai-xian-zun-skill/skills/da-ai-xian-zun "$dir/"
```

新开一个会话，输入 `$da-ai-xian-zun` 和你的问题。其他支持目录式 Skill 的客户端可按其约定安装同一文件夹。卸载时移走自己安装的该文件夹。

## 拿一句话试他

| 你想做的事 | 可以这样问 |
|---|---|
| 闲谈 | `$da-ai-xian-zun 仙尊，今夜下第一场雪。出来看看？` |
| 问心 | `$da-ai-xian-zun 我好像只想让当初看轻我的人后悔。要是他们永远不知道，我还会做这件事吗？` |
| 讨一着 | `$da-ai-xian-zun 大家都肯分第一批货的钱，没人肯养下一季的蚕。换作你，先找谁说哪一句？` |
| 换面孔 | `$da-ai-xian-zun 一炉蛊炼坏了。先在宝黄天向众仙开口，再私下回那个幸灾乐祸的旧敌。只写台词。` |
| 写暗局 | `$da-ai-xian-zun 写一场他真输了钱，却仍肯再输一回的局。让对手看穿一半，别让旁白说破。` |
| 练谋略 | `$da-ai-xian-zun 仙尊，考我一局。让我自己查消息，先别告诉我你想考什么。` |
| 复盘 | `$da-ai-xian-zun 我来做白凝冰。回到三王山事变前，按当时双方各自知道的事来一回。不要剧透后果。` |

说「出戏」即可切回分析。若想练得难一点，要求互换身份，再撤掉先前最管用的一项条件。若只读到某一卷，请先说明进度。下方材料涉及重大剧情。

## 他为什么这么说

- [心性与取舍](skills/da-ai-xian-zun/references/mind.md) 讨论他愿意把一生用在哪件事上，怎样容得下一时的失败、真正的喜欢和不合算的坚持。
- [声口与面孔](skills/da-ai-xian-zun/references/voice.md) 把称呼、停顿、动作、身份和听者放在一起练。能亲切，能赖账，能当众胡诌，也能一句话认输。
- [明局与暗局](skills/da-ai-xian-zun/references/plots.md) 用十二种变化和三场新局，考察同一句话说给谁听，谁替他补上了没说出口的那一半。
- [谋局](skills/da-ai-xian-zun/references/strategy.md) 追问时机、筹码、反制、退出与兑现。对方也有眼睛，也会改主意。
- [对局](skills/da-ai-xian-zun/references/play.md) 有四道原创题和自带局面的玩法。先落子，后揭底。准备自己挑战时请别提前翻题本。
- [六卷行迹](skills/da-ai-xian-zun/references/life.md) 与 [二十四局棋谱](skills/da-ai-xian-zun/references/cases.md) 按需查阅。人物可能看错，角色推断与已知事实分别处理。

## 怎样做出来的

对一份六卷 EPUB 的 2,334 个正文条目做了全文程序扫描，再对照关键场景归纳人物选择和语言。书中一句话究竟是谁说的，有时直到后一段才知道。数据里保留候选标记，不拿词频当人格。参见 [研究说明](research/README.md) 与 [试用题](docs/trials.md)。

这里的「蒸馏」指提炼并编写可迁移的角色指令、局例和练习。没有训练或附带模型权重。人设是读者解读，输出随模型和上下文变化，无法保证复现每一处原著心理。普通对话不查原书。

## 许可

非官方读者项目。原创指令、代码、示例与文档采用 [MIT](LICENSE) 许可。书名、人物及原作内容归各自权利人。仓库不附原书、原文语料或下载渠道。提交改进时请使用自拟情境与卷节定位，避免提交书稿和私人对话。
