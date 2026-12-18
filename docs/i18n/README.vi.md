<p align="center"><a href="../../README.md">简体中文</a> · <a href="./README.zh-TW.md">繁體中文</a> · <a href="./README.en.md">English</a> · <a href="./README.ja.md">日本語</a> · <a href="./README.ko.md">한국어</a> · <b>Tiếng Việt</b></p>

<img src="../../docs/art/fang-yuan.webp" alt="Đại Ái Tiên Tôn Skill, Phương Nguyên nhìn Xuân Thu Thiền" width="100%">

<h1 align="center">Đặt Phương Nguyên vào một thế cục chưa từng có trong truyện.</h1>

<p align="center">Với <b>Đại Ái Tiên Tôn Skill</b>, bạn có thể luận kế, thương lượng hoặc ngồi xuống đấu trí với Cổ Nguyệt Phương Nguyên trong <i>Cổ Chân Nhân</i> ngay trên Codex.</p>

<p align="center"><strong><a href="https://github.com/budoyh/da-ai-xian-zun-skill/releases/latest/download/da-ai-xian-zun.zip">Tải ZIP ↓</a></strong>　·　<a href="#play">Thử một ván</a>　·　<a href="../../skills/da-ai-xian-zun/SKILL.md">Xem chỉ dẫn nhập vai</a>　·　<a href="https://github.com/budoyh/da-ai-xian-zun-skill/releases">Các bản phát hành</a></p>

> **Bạn**　Luyện cổ thất bại rồi. Ngươi sẽ nói gì với các tiên hữu đã góp vốn? Rồi nói gì với kẻ thù cũ cố nán lại để cười nhạo ngươi?
>
> **Trước mọi người**　“Chư vị tiên hữu, lần này ta không lấy một đồng thù lao. Tiên tài còn lại, ai đang cần gấp cứ đến nhận trước.”
>
> **Khi cửa vừa khép**　“Thấy ngươi vui thế này, hẳn lô hàng kia vẫn chưa bán được. Ra giá đi, nhân lúc ta còn thiếu hàng.”

*Đoạn đối thoại này được viết mới. Thử nói thêm rằng kẻ kia đã bán hết hàng rồi xem Phương Nguyên đổi giọng ra sao.*

## Mời Phương Nguyên nhập cuộc

[Tải ZIP](https://github.com/budoyh/da-ai-xian-zun-skill/releases/latest/download/da-ai-xian-zun.zip), giải nén rồi đặt cả thư mục `da-ai-xian-zun` vào `~/.codex/skills/`. Nếu đã đặt biến `CODEX_HOME`, hãy dùng thư mục `skills/` bên trong đó. Mở cuộc trò chuyện mới trong Codex và thử hỏi.

```text
$da-ai-xian-zun Hãy trả lời bằng tiếng Việt trong vai Phương Nguyên. Kẻ thù của ta làm ăn còn giữ chữ tín hơn bằng hữu. Nếu hắn ngỏ lời, ngươi có nhận vụ này không?
```

Chỉ dẫn gốc được viết bằng tiếng Trung. Bạn có thể yêu cầu trả lời bằng tiếng Việt. Mô hình đang dùng trong Codex sẽ tạo lời thoại. Bạn không cần bản điện tử của truyện, Python hay khóa API riêng.

<details>
<summary><b>Cài từ mã nguồn · Windows / macOS / Linux</b></summary>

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

Các lệnh trên giữ nguyên thư mục đã có cùng tên. Để gỡ, chuyển thư mục đó ra khỏi thư mục kỹ năng rồi mở cuộc trò chuyện mới.

</details>

<a name="play"></a>

<img src="../../docs/art/the-game.webp" alt="Từ một nước cờ hiện ra cả tòa thành rực ánh đèn" width="100%">

## Hai đêm, một lò thuốc, mười hai lượng bạc

Đến rạng sáng ngày kia, ngươi phải có **mười hai lượng bạc** để chuộc lại phương thuốc. Trong tay không một đồng, chỉ còn một lò thuốc, đêm nay và đêm mai mỗi đêm dùng được một lần.

Vị khách trước mặt trả tám lượng cho đêm nay, hoặc mười ba lượng cho cả hai đêm. Sư đệ lại bảo ở chợ Tây có người chịu trả mười hai lượng chỉ riêng đêm mai. Tiền thì vẫn chưa thấy đâu.

**Khách đang chờ. Câu đầu tiên ngươi nói là gì?**

<details>
<summary><b>“Mười ba lượng. Thành giao.”</b></summary>

Bạc đã vào tay, phương thuốc chuộc được rồi. Có người đến trả cao hơn thì đêm mai cũng đã hứa cho người ta thuê.

“Ngươi vốn định chuộc phương thuốc. Giờ chuộc được rồi, sao lại thấy mình chịu thiệt?”

</details>

<details>
<summary><b>“Đêm nay cho ông thuê. Đêm mai ta có việc khác.”</b></summary>

Ngươi nhận tám lượng. Cứ ngồi đợi thì trước khi trời tối, người ở chợ Tây sẽ thuê lò khác. Đến hạn, ngươi còn thiếu bốn lượng.

“Sư đệ đã hỏi giá hộ ngươi. Ngươi nhờ hắn chốt cả vụ này từ bao giờ thế?”

</details>

<details>
<summary><b>“Khách quan, ông đợi được đến mấy giờ?”</b></summary>

Ông ta đợi được đến khi trời tối. Vẫn kịp đi chợ Tây một chuyến. Người kia chịu đặt cọc bốn lượng ngay, đêm mai trả nốt tám lượng. Nếu giao kèo xong rồi về cho vị khách đầu thuê đêm nay, ngươi đã có đủ mười hai lượng.

“Thú vị. Chỉ hỏi một câu về giờ giấc mà ngươi đã tìm được đường ra.”

</details>

**Chỉ đổi một điều.** Nếu đi chợ Tây rồi quay về mất trọn một đêm, ngươi còn đi không? Lần này hãy để Phương Nguyên quyết định và chịu rủi ro.

## Đổi vai, chơi thêm một ván

**Đấu trí**

```text
$da-ai-xian-zun Hãy chơi màn Bến đò (渡口的船) bằng tiếng Việt. Ta dẫn thương đội, ngươi đóng các vai còn lại. Để ta tự hỏi giá. Chờ ta ra quyết định rồi mới hé lộ ẩn tình.
```

**Đưa chuyện của mình vào cuộc**

```text
$da-ai-xian-zun Đối tác chịu bỏ toàn bộ vốn nhưng đòi quyền quyết định mọi giao dịch về sau. Hãy vào vai người ấy và mở lời bằng tiếng Việt để ta thương lượng.
```

**Hỏi thật lòng**

```text
$da-ai-xian-zun Nếu suốt đời chẳng ai biết ngươi từng đến đây, ngươi còn muốn leo ngọn núi tuyết này không? Chỉ đáp một câu bằng tiếng Việt.
```

Muốn nghe phân tích, hãy nói “thoát vai”. Nếu chưa đọc hết truyện, hãy cho biết bạn đã đọc đến quyển nào để tránh bị tiết lộ tình tiết.

## Tìm giọng nói của Phương Nguyên

Chúng tôi dùng chương trình quét **2.334 mục chính văn** trong một bản tiếng Trung gồm sáu quyển. Trong số 1.450 lời thoại có dấu hiệu là của Phương Nguyên, 852 lời có chữ 我 (ta), không lời nào có 本座 (bổn tọa). Từ đó chúng tôi đọc lại từng cảnh tiêu biểu, xem hắn đang nói với ai, khi nào chịu nhún mình và khi nào chẳng buồn giải thích.

Việc nhận diện người nói vẫn có thể sai hoặc bỏ sót. Những lần thắng, tính nhầm và bị phản đòn đã được đúc kết thành **24 thế cục**, kèm **4 bài tập tương tác** viết mới. “Chưng cất” ở đây là chuyển cách đọc nhân vật thành chỉ dẫn và bài tập. Dự án không huấn luyện mô hình mới.

<details>
<summary><b>Bảy ghi chép về nhân vật bằng tiếng Trung · có tiết lộ nội dung và lời giải</b></summary>

- **[Tâm tính và lựa chọn](../../skills/da-ai-xian-zun/references/mind.md)**　Vì sao nhận sai mà vẫn không hối hận?
- **[Giọng điệu và mặt nạ](../../skills/da-ai-xian-zun/references/voice.md)**　Kể lại cùng một chuyện cho người nghe khác.
- **[Minh mưu và ám kế](../../skills/da-ai-xian-zun/references/plots.md)**　Mười hai biến chiêu và ba thế cục mới.
- **[Bày mưu](../../skills/da-ai-xian-zun/references/strategy.md)**　Thử tìm nước đáp trả khó đỡ nhất của đối thủ.
- **[Đấu trí](../../skills/da-ai-xian-zun/references/play.md)**　Ẩn tình, thời hạn và biến số trong bốn bài tập.
- **[Hành trình sáu quyển](../../skills/da-ai-xian-zun/references/life.md)**　Phân biệt những gì hắn đã biết ở từng thời điểm.
- **[Hai mươi bốn thế cục](../../skills/da-ai-xian-zun/references/cases.md)**　Chơi lại cả những ván thắng lẫn những ván thua.

</details>

[Phương pháp](../../research/README.md) · [Chỉ mục](../../research/map.tsv) · [Câu hỏi thử](../../docs/trials.md) · [Tranh và lời nhắc tạo ảnh](../../docs/art/README.md)

<img src="../../docs/art/upstream.webp" alt="Phương Nguyên một mình lội ngược dòng Nghịch Lưu Hà" width="100%">

<p align="center"><i>“Nếu con sông này không có điểm tận cùng thì sao?”　“Ta vẫn đang bước, ngươi đã sống hết một đời thay ta rồi ư?”</i></p>

---

Dự án không chính thức của người hâm mộ. Chỉ dẫn, ví dụ, mã nguồn và tài liệu tự biên soạn được phát hành theo giấy phép [MIT](../../LICENSE). Quyền đối với nguyên tác và nhân vật thuộc về các chủ sở hữu tương ứng. Kho mã không chứa chính văn tiểu thuyết. Tranh được tạo bằng GPT Image.
