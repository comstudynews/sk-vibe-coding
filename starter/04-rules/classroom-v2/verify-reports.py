"""기준 가상 데이터를 읽고 보고서 기대값을 계산한다. AI 실행 또는 배포 시험 아님."""
import json
import sys
from pathlib import Path

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "day02-recovery/public/tasks.json"
tasks = json.loads(path.read_text(encoding="utf-8-sig"))
assert isinstance(tasks, list), "배열이어야 함"
assert len({t["id"] for t in tasks}) == len(tasks), "중복 ID"
assert all(t["status"] in {"done", "todo"} for t in tasks), "잘못된 상태"
def counts(rows):
    n = len(rows)
    done = sum(t["status"] == "done" for t in rows)
    return n, done, round(done / n * 100, 2) if n else 0

for team in ("전체", "품질", "운영", "기획"):
    selected = tasks if team == "전체" else [t for t in tasks if t["team"] == team]
    n, done, rate = counts(selected)
    print(f"{team}: 총 {n}건, 완료 {done}건, 완료율 {rate:g}%")
print("빈 입력:", counts([]))
assert counts([]) == (0, 0, 0)
