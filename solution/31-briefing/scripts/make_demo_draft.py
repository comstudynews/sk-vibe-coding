"""연결 실패 시 가상 예시로만 수행하는 오프라인 연습."""
from publish import ROOT,read
x=read(ROOT/"data/demo-source.json")
out=ROOT/"output";out.mkdir(exist_ok=True)
rows=[f"# 업무 브리핑 {x['date']}","## 일정"]
rows += [f"- {r['time']} {r['title']}" for r in x["schedule"]]
rows += ["## 미완료 이슈"]+[f"- {r['id']} {r['title']}" for r in x["issues"]]
rows += ["## 근거","가상 예시 · 실제 MCP 조회 아님","## 검토","사람 검토 대기"]
(out/"briefing-draft.md").write_text("\n".join(rows)+"\n",encoding="utf-8")
print("가상 초안 생성. 실제 MCP, AI 호출, 검토 통과로 간주하지 않음.")
