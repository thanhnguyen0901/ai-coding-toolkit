# AI Coding Toolkit

Mở một repo trong VS Code và gọi `$vibe-init` từ Codex để tạo hướng dẫn theo cấu trúc dự án. Đây là skill Markdown do Codex thực thi. Không cần GitHub MCP, API key riêng hay dịch vụ chạy nền. Mỗi lần gọi vẫn dùng hạn mức Codex.

## Cài một lần trên mỗi máy

Trong Codex, gửi yêu cầu sau khi máy có quyền đọc repo riêng tư này.

```text
$skill-installer Install https://github.com/thanhnguyen0901/ai-coding-toolkit/tree/main/skills/vibe-init as a user skill.
```

Nếu installer chưa có quyền GitHub, dùng Git đã đăng nhập trên máy. Chạy trong thư mục chứa các repo cá nhân, bên ngoài project đích.

### macOS hoặc Linux

```bash
git clone https://github.com/thanhnguyen0901/ai-coding-toolkit.git &&
mkdir -p "$HOME/.agents/skills" &&
ln -s "$PWD/ai-coding-toolkit/skills/vibe-init" "$HOME/.agents/skills/vibe-init"
```

Chỉ tạo liên kết khi chưa có thư mục vibe-init. Khi cập nhật, kiểm tra thay đổi trước khi chạy git pull --ff-only trong repo toolkit.

### Windows PowerShell

```powershell
git clone https://github.com/thanhnguyen0901/ai-coding-toolkit.git
New-Item -ItemType Directory -Force "$HOME/.agents/skills" | Out-Null
if (!(Test-Path "$HOME/.agents/skills/vibe-init")) {
  Copy-Item -Recurse ./ai-coding-toolkit/skills/vibe-init "$HOME/.agents/skills/"
}
```

Bản sao Windows cần cập nhật thủ công. Khởi động lại Codex nếu skill chưa hiện trong /skills. Không dán token vào chat.

## Dùng trong project A

Mở thư mục gốc của một Git repo trong VS Code. Chọn một yêu cầu trong tab Codex.

| Yêu cầu | Kết quả dự kiến |
| --- | --- |
| `$vibe-init preview` | Khảo sát và báo kế hoạch, không ghi file |
| `$vibe-init minimal` | Chỉ tạo AGENTS.md nếu thiếu |
| `$vibe-init` | Tạo AGENTS.md và hai skill theo dự án |
| `$vibe-init Dự kiến .NET 8, React, PostgreSQL` | Ghi nhận stack dự kiến nếu repo trống |

Kiểm tra git status --short -uall và đọc file mới trước khi commit. Mở phiên Codex mới để dùng hướng dẫn vừa tạo.

- `$vibe-feature Thêm tìm kiếm sản phẩm theo tên và kiểm tra trường hợp không có kết quả.`
- `$vibe-fix Khi đổi bộ lọc ở trang 3, danh sách phải trở về trang 1.`

## Kiểm tra nhanh

1. Chạy preview trong repo thử nghiệm. Kiểm tra trạng thái Git không đổi.
2. Chạy chế độ mặc định. Kiểm tra AGENTS.md và .agents/skills/{vibe-feature,vibe-fix}/SKILL.md. Đối chiếu lệnh build và test với CI hoặc manifest.
3. Chạy lại và kiểm tra các file có sẵn giữ nguyên. Với repo trống, bổ sung lệnh sau khi tạo source bằng yêu cầu cập nhật riêng.
4. Kiểm tra không có thay đổi source, cài dependency hoặc commit tự động.

Skill hướng dẫn hành vi của model. Kết quả có thể khác giữa các phiên. Graphify chỉ được đề xuất khi việc truy vết phụ thuộc lặp lại thường xuyên.
