"""조회 실패 시 명시적인 가상 예시로 연습한다."""
from publish import ROOT,read,expected_draft
out=ROOT/"output";out.mkdir(exist_ok=True)
(out/"review.json").unlink(missing_ok=True)
(out/"briefing-draft.md").write_text(expected_draft(read(ROOT/"data/demo-source.json")),encoding="utf-8")
print("가상 초안 생성. 실제 MCP 및 AI 검토가 아닙니다.")
