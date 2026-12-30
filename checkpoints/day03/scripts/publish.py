"""가상 자료 전용 로컬 승인 게이트. 악의적 파일/프로세스 조작을 막는 보안 경계는 아니다."""
import argparse, hashlib, json, os, re, tempfile
from datetime import date, time, datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(path): return json.loads(path.read_text(encoding="utf-8"))
def digest(data): return hashlib.sha256(json.dumps(data,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()).hexdigest()
def validate(x,day=None,receipt=None,root=ROOT):
    if not isinstance(x,dict): raise ValueError("자료 객체 필요")
    requested=x.get("date")
    if not isinstance(requested,str) or date.fromisoformat(requested).isoformat()!=requested: raise ValueError("YYYY-MM-DD 필요")
    if day is not None and requested!=day: raise ValueError("요청 날짜 불일치")
    if x.get("source") not in ("demo","mcp") or not isinstance(x.get("note"),str) or not x["note"].strip():raise ValueError("출처와 근거 필요")
    clean={}
    for k,keys in (("schedule",("time","title")),("issues",("id","title","status"))):
        rows=x.get(k)
        if not isinstance(rows,list):raise ValueError(k+" 배열 필요")
        clean[k]=[]
        seen=set()
        for row in rows:
            if not isinstance(row,dict) or not all(isinstance(row.get(f),str) and row[f].strip() for f in keys):raise ValueError(k+" 필드 누락")
            if k=="schedule":
                if time.fromisoformat(row["time"]).strftime("%H:%M")!=row["time"]:raise ValueError("HH:MM 필요")
                key=(row["time"],row["title"])
            else:
                if row["status"]!="open":raise ValueError("미완료 이슈만 공개")
                key=row["id"]
            if key in seen:raise ValueError("중복 데이터")
            seen.add(key);clean[k].append({f:row[f] for f in keys})
    if x["source"]=="mcp":
        if not isinstance(receipt,dict) or receipt.get("tools")!=["get_schedule","list_open_tickets"] or receipt.get("data")!=x or receipt.get("sha256")!=digest(x):raise ValueError("독립 MCP 조회 기록 불일치")
        expected_schedule=read(root/"data/schedule.json").get(requested,[])
        expected_issues=[r for r in read(root/"data/tickets.json") if r["status"]=="open"]
        if clean!={"schedule":expected_schedule,"issues":expected_issues}:raise ValueError("가상 원본과 불일치")
    else:
        demo=read(root/"data/demo-source.json")
        if requested!=demo["date"] or any(clean[k]!=demo[k] for k in clean):raise ValueError("등록된 가상 예시와 불일치")
    return {"date":requested,**clean,"source":x["source"],"review":"교육용 검토 승인(실행자 확인)"}

def expected_draft(source):
    rows=[f"# 업무 브리핑 {source['date']}",f"## 일정 ({len(source['schedule'])}건)"]
    rows += [f"- {r['time']} {r['title']}" for r in source["schedule"]] or ["- 해당 항목 없음"]
    rows += [f"## 미완료 이슈 ({len(source['issues'])}건)"]
    rows += [f"- {r['id']} {r['title']}" for r in source["issues"]] or ["- 해당 항목 없음"]
    rows += ["## 근거", "독립 MCP 조회 기록" if source["source"]=="mcp" else "가상 예시 · 실제 MCP 조회 아님","## 검토","사람 검토 대기"]
    return "\n".join(rows)+"\n"

def draft_lines(text):
    """빈 줄, 줄 끝 공백, 일반 Markdown 목록 기호만 통일한다."""
    lines=[]
    for line in text.splitlines():
        if not line.strip():
            continue
        line=line.rstrip(" \t")
        line=re.sub(r"^[-+*][ \t]+", "- ", line)
        lines.append(line)
    return lines

def check_draft(source,draft):
    expected=draft_lines(expected_draft(source))
    actual=draft_lines(draft)
    section="제목·날짜"
    for index,wanted in enumerate(expected):
        if wanted.startswith("## "):
            section=wanted[3:].split(" (")[0]+" 제목·건수"
        elif section.endswith(" 제목·건수"):
            section=section.removesuffix(" 제목·건수")+" 내용"
        if index>=len(actual):
            raise ValueError(f"초안 {section} 누락 (항목 {index+1})")
        if actual[index]!=wanted:
            raise ValueError(f"초안 {section} 불일치 (항목 {index+1}): 기대값 {wanted!r}, 실제값 {actual[index]!r}")
    if len(actual)>len(expected):
        raise ValueError(f"초안에 불필요한 추가 항목이 있습니다 (항목 {len(expected)+1})")

def verify_review(source,draft,review):
    check_draft(source,draft)
    if not isinstance(review,dict): raise ValueError("검토 기록 객체 필요")
    if review.get("source_sha256")!=digest(source) or review.get("draft_sha256")!=hashlib.sha256(draft.encode()).hexdigest():raise ValueError("검토 대상 변경 또는 검토 누락")
    for key in ("facts","format"):
        if not isinstance(review.get(key),str) or review[key]!="pass":raise ValueError("검토 반려 또는 누락")

def atomic_write(path,data):
    path.parent.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w",encoding="utf-8",dir=path.parent,delete=False) as f:
        tmp=Path(f.name);json.dump(data,f,ensure_ascii=False,indent=2);f.write("\n")
    try: os.replace(tmp,path)
    finally: tmp.unlink(missing_ok=True)

def main():
    p=argparse.ArgumentParser();p.add_argument("input",type=Path);p.add_argument("--date",required=True);p.add_argument("--demo",action="store_true");a=p.parse_args()
    try:
        x=read(a.input);out=ROOT/"output"
        if not isinstance(x,dict):raise ValueError("자료 객체 필요")
        if a.demo != (x.get("source")=="demo"):raise ValueError("데모 모드는 --demo를 명시해야 함")
        receipt=None if a.demo else read(out/"receipt.json")
        if not a.demo:
            status=read(out/"lookup-status.json")
            if not isinstance(status,dict) or status.get("status")!="success" or not x.get("run_id") or status.get("run_id")!=x["run_id"] or status.get("date")!=a.date:
                raise ValueError("마지막 조회 실패 또는 조회 기록 불일치")
        data=validate(x,a.date,receipt)
        verify_review(x,(out/"briefing-draft.md").read_text(encoding="utf-8"),read(out/"review.json"))
    except (ValueError,TypeError,KeyError,OSError) as e:
        print("공개 중단:",e);return 2
    print(json.dumps(data,ensure_ascii=False,indent=2))
    try: approved=input("원본·초안·검토 의견 및 공개 범위를 직접 확인했습니다. APPROVE 입력: ").strip()=="APPROVE"
    except EOFError: approved=False
    with (out/"approval.jsonl").open("a",encoding="utf-8") as f:
        f.write(json.dumps({"date":a.date,"source":x["source"],"sha256":digest(x),"result":"approved" if approved else "rejected","timestamp":datetime.now(timezone.utc).isoformat()})+"\n")
    if not approved: print("반려: 공개 파일 변경 없음");return 1
    atomic_write(ROOT/"public/briefing.json",data)
    print("로컬 공개 파일 갱신. Git push/배포는 별도 승인 후 수동 진행.")
    return 0
if __name__=="__main__": raise SystemExit(main())
