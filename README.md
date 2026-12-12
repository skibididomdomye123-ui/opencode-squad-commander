# opencode-squad-commander

Một **skill + bộ agents cho OpenCode** giúp agent chính đóng vai **Commander**:
tự recon project, tự quyết project cần những lane chuyên môn nào
(Backend / Frontend / Database / QA / DevOps / Security), spawn các lane
**song song cùng lúc**, và điều phối chúng "chat" với nhau qua một
**team board** dùng chung — thay vì một agent ôm hết mọi tầng theo kiểu tuần tự.

> A **skill + agent pack for OpenCode** that turns your primary agent into a
> **commander**: recon the project, decide which specialist lanes are needed
> (Backend / Frontend / Database / QA / DevOps / Security), spawn those lanes
> **in parallel**, and coordinate their communication through a shared team
> board — instead of one agent hand-rolling every layer sequentially.

## Cách hoạt động / How it works

```
Request ─► Commander (primary agent)
             │
             ├─ 1. Recon: quét dấu hiệu stack (package.json, prisma/, migrations/, web/, server/, Docker/CI...)
             ├─ 2. Mission table (.opencode/team/mission.md): lane nào cần, sở hữu file nào, phụ thuộc gì
             │        └─ task nhỏ 1 lane duy nhất → làm solo, không spawn (solo gate)
             ├─ 3. Chốt contract (.opencode/team/contracts/): API DTO / schema / status codes — đóng băng trước khi code
             ├─ 4. Spawn song song: database → (backend ∥ frontend) → qa (+ security khi đụng auth/secret)
             ├─ 5. Chat qua board.md + commander relay (xem giới hạn thật bên dưới)
             └─ 6. Commander integrate file dùng chung, QA verify độc lập, báo cáo cuối
```

**Giới hạn thật của OpenCode (nói thẳng để không kỳ vọng sai):** subagent chạy
trong session riêng, **không nhắn tin trực tiếp peer-to-peer được**. Vì vậy
"chat với nhau" được thực hiện bằng hai kênh do Commander điều phối:
(1) **team board** append-only trong `.opencode/team/board.md` + `inbox-<lane>.md`
với envelope chuẩn `[from -> to | QUESTION/ANSWER/BLOCKER/HANDOFF/DONE | refs]`,
(2) Commander chuyển tin tới đúng session của từng lane. Board cũng là trí nhớ
bền vững — sống sót qua compaction và session mới.

> Honest limitation: OpenCode subagents run in isolated sessions and cannot
> message each other directly. "Chatting" therefore happens via the shared,
> append-only team board plus commander relay to each lane's session — and
> the board doubles as durable memory across compaction/new sessions.

## Cài đặt / Install

Yêu cầu: OpenCode v2 (đã test thiết kế theo docs V2: skills ở
`.opencode/skills/<id>/SKILL.md`, agents ở `.opencode/agents/<name>.md`).

```powershell
git clone https://github.com/<your-username>/opencode-squad-commander.git
cd opencode-squad-commander
.\install.ps1                 # cài vào project hiện tại (.opencode/)
.\install.ps1 -Scope Global   # cài toàn cục (~/.config/opencode) — dùng cho mọi project
```

```bash
git clone https://github.com/<your-username>/opencode-squad-commander.git
cd opencode-squad-commander
./install.sh            # project-local
./install.sh global     # ~/.config/opencode
```

Cài tay cũng được: copy 3 thư mục `skills/`, `agents/`, `commands/` vào
`~/.config/opencode/` (global) hoặc `.opencode/` của project. Sau khi cài,
trong OpenCode chạy `/reload` hoặc mở session mới.

Tuỳ chọn: đặt Commander làm agent mặc định bằng cách merge snippet trong
[`opencode.example.jsonc`](opencode.example.jsonc) vào `opencode.json(c)` của bạn
(chỉ uncomment dòng `default_agent`). Các agent file đã tự chứa permissions,
không cần khai báo lại model — **không agent nào hardcode model**, mỗi máy tự
dùng provider/model của mình. Muốn ghim model cho một lane, thêm vào file agent đó:

```yaml
model: <provider>/<model>#<variant>   # ví dụ format: anthropic/claude-sonnet-5-5#high
```

## Sử dụng / Usage

```text
/squad thêm tính năng comments cho app này (React web/ + Node server/ + Prisma)
/squad fix lỗi nút bấm bị lệch 4px trong Header     ← commander tự nhận diện: task 1 lane → làm solo, không spawn đội
```

Hoặc gõ `@squad-commander` trong prompt, hoặc chọn agent **squad-commander** làm
primary agent rồi ra yêu cầu bình thường.

Ví dụ một mission thật sẽ tạo ra trong project của bạn:

```text
.opencode/team/
  mission.md                 bảng mission: lane / agent / owns / forbidden / depends / done-check
  board.md                   nhật ký chat giữa các lane (envelope chuẩn)
  contracts/comments-v1.md   contract đã đóng băng (commander sở hữu)
  reports/backend-report.md  báo cáo từng lane
  inbox-frontend.md          thư riêng cho từng lane
```

## Thêm lane mới / Adding a lane

Commander tự chọn lane từ catalog; nếu project cần chuyên môn lạ (mobile,
data/ML, docs...), commander dùng built-in `general` với brief mở đầu
`ROLE: <lane>.` — xem mục "Unknown lane fallback" trong skill. Muốn lane đó
thành lane chính thức: copy `.opencode/agents/backend.md` thành
`.opencode/agents/<tên-lane>.md`, sửa `description` + thân prompt, thêm quyền
spawn cho lane đó vào `squad-commander.md`, và thêm một dòng tín hiệu nhận diện vào
`references/routing-matrix.md` trong skill.

## Cấu trúc repo / Repo layout

```text
.opencode/
  skills/squad-commander/
    SKILL.md                  workflow của commander (auto-invoke theo description)
    references/
      routing-matrix.md       tín hiệu stack → lane, luật phụ thuộc, solo gate
      comm-protocol.md        board/inbox, envelope chat, vòng relay
      mission-brief.md        template mission table / lane brief / lane report
  agents/                     squad-commander (primary, "Commander") + backend/frontend/database/qa/devops/security (subagent)
  commands/squad.md           lệnh /squad
install.ps1 / install.sh      cài vào global hoặc project
opencode.example.jsonc        snippet merge tuỳ chọn (default_agent...)
tests/
  validate.py                 kiểm tra cấu trúc (frontmatter, mode, permissions...) — chạy: python tests/validate.py
  scenarios.md                kịch bản test RED/GREEN
  baseline-results.md         bằng chứng baseline (chưa có skill) vs GREEN
docs/superpowers/specs/       design doc gốc
```

## Đẩy lên GitHub (cho maintainer) / Publishing

Repo này tạo sẵn ở local. Để publish: tạo repo rỗng tên
`opencode-squad-commander` trên github.com (đừng tick "add README"), rồi:

```powershell
git remote add origin https://github.com/<username>/opencode-squad-commander.git
git branch -M main
git push -u origin main
```

## License

MIT — xem [LICENSE](LICENSE).
