import argparse
from datetime import date
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def validate(x):
    if not isinstance(x,dict): raise ValueError("자료 객체 필요")
    day=x.get("date");date.fromisoformat(day)
    if x.get("source") not in ("demo","mcp") or not isinstance(x.get("note"),str) or not x["note"].strip():raise ValueError("출처와 근거 필요")
    for k,keys in (("schedule",("time","title")),("issues",("id","title","status"))):
        rows=x.get(k)
        if not isinstance(rows,list):raise ValueError(k+" 배열 필요")
        for row in rows:
            if not isinstance(row,dict) or not all(isinstance(row.get(f),str) and row[f].strip() for f in keys):raise ValueError(k+" 필드 누락")
            if k=="issues" and row["status"]!="open":raise ValueError("미완료 이슈만 공개")
    # 의도한 필드만 공개한다. 자유 입력 note는 사람이 확인하되 화면 공개를 제한한다.
    return {"date":day,"schedule":[{"time":r["time"],"title":r["title"]} for r in x["schedule"]],"issues":[{"id":r["id"],"title":r["title"],"status":r["status"]} for r in x["issues"]],"source":x["source"],"review":"교육용 검토 승인(실행자 확인)"}

def main():
    p=argparse.ArgumentParser();p.add_argument("input",type=Path,help="교육용 source JSON 경로");args=p.parse_args()
    data=validate(json.loads(args.input.read_text(encoding="utf-8")))
    print(json.dumps(data,ensure_ascii=False,indent=2))
    if input("가상 자료 및 공개 범위를 검토했습니다. public에 기록하려면 APPROVE 입력: ").strip()!="APPROVE":
        print("반려: 공개 파일 변경 없음");return
    (ROOT/"public/briefing.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("로컬 공개 파일 갱신. Git push/배포는 별도의 사람 승인 후 수동 진행.")
if __name__=="__main__":main()
