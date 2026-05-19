# LLM Company

Template cho một “công ty” AI gồm 4 vai trò:

- **Boss**: tương tác trực tiếp với chủ tịch, đọc tài liệu qua MCP ngoài như Jira, Figma, Confluence, GitLab, lập kế hoạch và phân công.
- **Expert**: mô hình mạnh nhất, đắt nhất, chỉ dùng khi vấn đề khó, rủi ro cao hoặc cả đội bị kẹt.
- **Employee**: chăm chỉ, chuyên nghiệp, nhận tài liệu vừa đủ để làm việc; có thể tách việc nhỏ và giao lại cho intern.
- **Unpaid Intern**: chỉ làm task rõ ràng, nhỏ, “cho gì code nấy”.

Profile model mặc định:

- **Boss**: Claude Sonnet, chạy trực tiếp trong IDE.
- **Expert**: Claude Opus, gọi qua LiteLLM server riêng.
- **Employee**: Claude Haiku, gọi qua LiteLLM server riêng.
- **Unpaid Intern**: Local LLM, ví dụ Ollama route, best-effort.

Boss chỉ nói chuyện với 3 vai trò còn lại qua **một MCP duy nhất**: `department-mcp`.
Boss không phải role trong department; Boss chạy trực tiếp trong IDE với bạn. MCP phòng ban chỉ quản lý Expert, Employee và Intern, nhưng vẫn có tool accounting để ghi token của Boss.

## Cấu trúc

```text
.
├── CLAUDE.md                         # Entrypoint cho Boss trong Claude Code / IDE agent
├── AGENTS.md                         # Entrypoint chung cho agent IDE
├── .cursor/rules/llm-company.mdc     # Rule tự nạp cho Cursor
├── config/
│   ├── mcp_config.example.json       # Cấu hình MCP mẫu cho client
│   ├── costs.example.json            # Giá model mẫu để tính token/cost
│   ├── litellm.example.json          # Route model qua LiteLLM riêng
│   └── personas.json                 # Khung tính cách / năng lực 4 vai trò
├── docs/
│   ├── README.md                     # Quy ước layout docs
│   ├── architecture.md               # Kiến trúc template
│   └── workflow.md                   # Quy trình làm việc đề xuất
│   ├── skills/
│   │   ├── SKILLS.md                 # Registry kỹ năng
│   │   └── <skill-name>/SKILL.md     # Kỹ năng nạp dần cho Boss
│   ├── rules/
│   │   ├── RULES.md                  # Registry luật
│   │   └── <rule-name>/RULE.md       # Rule module theo kebab-case
│   └── workflows/
│       ├── WORKFLOW.md               # Registry workflow
│       ├── vibe-coding.md            # Loop coding mặc định
│       ├── new-product.md            # Tạo sản phẩm mới
│       ├── legacy-task-intake.md     # Nhận code cũ và tạo task mới
│       ├── feature-delivery.md       # Luồng làm feature
│       └── bug-fix.md                # Luồng sửa bug
├── tools/
│   ├── README.md                     # Quy ước tool registry
│   └── registry.json                 # Registry tool dùng lại
├── src/llm_company/
│   ├── agents/
│   │   ├── boss.py                   # Prompt + helper cho Boss
│   │   └── personas.py               # Loader persona
│   └── department_mcp/
│       ├── models.py                 # Schema task/delegation
│       └── server.py                 # MCP phòng ban công ty
└── pyproject.toml
```

## Dùng với IDE agent

Khi mở repo trong Cursor, Claude Code, Antigravity hoặc IDE agent tương tự:

1. Cho agent đọc `CLAUDE.md` hoặc `AGENTS.md`.
2. Agent tiếp tục đọc `docs/rules/RULES.md`.
3. Agent chọn skill từ `docs/skills/SKILLS.md`.
4. Agent đọc `docs/workflows/WORKFLOW.md` rồi dùng workflow trong `docs/workflows/` theo loại việc.
5. Khi cần phân công nội bộ, agent dùng MCP `department`.

Cursor có rule tự nạp tại `.cursor/rules/llm-company.mdc`.

## Hai workflow chính của công ty

### Tạo sản phẩm mới

Boss dùng `docs/workflows/new-product.md` để:

- coi BA docs trong Confluence là source of truth,
- ưu tiên Figma/design cho UI nếu design lệch mô tả BA nhưng vẫn phải giữ feature intent của BA,
- xác định lát cắt sản phẩm đầu tiên,
- chọn kiến trúc,
- viết test trước theo TDD,
- phát hiện cấu trúc lặp,
- ưu tiên code generator nếu có lặp,
- giao việc bằng TODO marker rõ ràng.

### Nhận code cũ và tạo task mới

Boss dùng `docs/workflows/legacy-task-intake.md` để:

- đọc cấu trúc code hiện tại,
- học phong cách code và test của team,
- tạo/mở rộng code generator theo pattern hiện có,
- linh hoạt chọn skill/rule theo tình huống,
- đọc BA/design để quyết định behavior và UI,
- viết failing test trước khi giao implementation,
- frame task mới,
- quét pattern lặp,
- viết hoặc mở rộng generator trước khi custom code nếu hợp lý,
- giao Employee/Intern chỉ sửa trong vùng TODO được chỉ định.

TODO marker bắt buộc:

```text
TODO: <Mã todo>: <nội dung todo>
```

Ví dụ:

```text
TODO: GEN-001: Add generator for repeated MCP tool wrappers.
TODO: LG-002: Fill custom adapter logic for imported legacy module.
```

Boss là owner của TDD: Boss viết hoặc định nghĩa test, giao implementation cho Employee/Intern, rồi verify lại bằng test và review diff. Boss không được tham việc khi implementation đã đủ rõ để giao.

Boss cũng là owner của design interpretation: Boss đọc Figma, viết UI brief ngắn gọn, rồi giao Employee với `allowed_design_refs` cụ thể. Employee/Intern không tự đọc lại toàn bộ Figma để tránh double-read và lệch diễn giải.

Boss cũng phải tự tối ưu vận hành: task quá nhỏ thì Boss tự làm, implementation rõ thì giao Employee, rủi ro cao mới hỏi Expert, Intern chỉ dùng khi local LLM available. Nếu phải đọc Jira/Figma/Confluence/GitLab nhiều lần, Boss nên viết tool trích xuất/cache context cục bộ rồi đưa packet gọn vào department MCP, thay vì gọi MCP tài liệu lặp lại.

Reusable tools phải lưu tập trung trong `tools/` và đăng ký ở `tools/registry.json`. Trước khi tạo tool mới, Boss phải kiểm tra registry; nếu có tool na ná thì merge/extend tool cũ.

Employee dev UI bằng packet của Boss: `ui_brief`, `allowed_design_refs`, failing tests, TODO marker và style codebase. Employee không cần đọc tài liệu rộng. Nếu vòng lặp sửa lỗi quá nhiều, Boss tăng `boss_frustration`; vượt ngưỡng mặc định `70` hoặc quá `2` retry thì Boss tự làm phần implementation còn lại, trừ khi blocker cần Expert.

## Token và chi phí

Giá mẫu nằm ở `config/costs.example.json`. MCP tính:

```text
actual routed cost = token của từng role * giá model role đó
boss-only baseline = cùng lượng token đó * giá model Boss
savings = boss-only baseline - actual routed cost
```

Boss cũng phải ghi token usage của chính mình qua `record_usage` khi provider trả usage data. Nếu dùng Expert nhiều, savings có thể âm.

## Cài đặt

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Chạy MCP phòng ban

```bash
llm-company-department-mcp
```

Server dùng stdio để MCP client kết nối. Mặc định log task vào:

```text
.llm-company/department_tasks.jsonl
```

Có thể đổi bằng biến môi trường:

```bash
LLM_COMPANY_STATE_DIR=/path/to/state llm-company-department-mcp
```

## Tool MCP chính

- `company_directory`: xem vai trò, năng lực, quy tắc dùng từng người.
- `create_assignment`: boss tạo phiếu giao việc có role, context, acceptance criteria.
- `delegate_to_expert`: hỏi expert qua LiteLLM khi cần reasoning mạnh.
- `delegate_to_employee`: giao việc cho employee qua LiteLLM.
- `delegate_to_intern`: giao việc nhỏ, rõ, phạm vi hẹp cho local LLM intern qua LiteLLM/Ollama route.
- `list_assignments`: xem các phiếu đã tạo gần đây.
- `record_usage`: ghi token/cost cho Boss hoặc role nội bộ.
- `cost_report`: tổng hợp token, chi phí thực tế và tiết kiệm so với dùng Boss model cho mọi việc.
- `department_runtime_status`: xem route LiteLLM và trạng thái availability của các role.

Các delegation tool dispatch qua LiteLLM mặc định và trả về cả assignment packet lẫn kết quả dispatch. `create_assignment` có thể chỉ tạo packet nếu cần chuẩn bị trước.

Employee và Expert được thiết kế để gọi qua LiteLLM server riêng của bạn. Mặc định route là Claude Opus cho Expert và Claude Haiku cho Employee. Intern dùng local LLM, ví dụ Ollama, và là best-effort; khi Intern không có, Boss phải fallback sang Employee hoặc tự xử lý task rất nhỏ nếu overhead giao việc lớn hơn công việc.

## Cấu hình MCP client mẫu

Xem [config/mcp_config.example.json](config/mcp_config.example.json). File này có:

- `department`: MCP nội bộ của công ty AI.
- `jira`, `figma`, `confluence`, `gitlab`: placeholder để bạn thay command/env theo MCP server thực tế đang dùng.

Route LiteLLM mẫu nằm ở [config/litellm.example.json](config/litellm.example.json).

## Boss Agent

Boss prompt nằm ở [src/llm_company/agents/boss.py](src/llm_company/agents/boss.py). Boss được thiết kế để:

1. Hỏi chủ tịch khi yêu cầu còn mơ hồ hoặc có quyết định sản phẩm quan trọng.
2. Đọc tài liệu từ MCP ngoài.
3. Tạo plan/architecture.
4. Giao việc qua `department-mcp`.
5. Chỉ hỏi expert khi rủi ro hoặc độ khó đáng tiền.
6. Giao task rõ ràng cho employee, và để employee tự bóc tách intern-level task.
