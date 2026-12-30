"""사실/형식 검토자 의견 확인 후 사람이 실행하는 교육용 기록 도구."""
import argparse, hashlib, sys
from pathlib import Path
from publish import ROOT,read,digest,atomic_write,check_draft,validate
def main():
    p=argparse.ArgumentParser();p.add_argument("source",type=Path)
    if sys.argv[1:] in (["-h"],["--help"]):
        p.parse_args()
    out=ROOT/"output"
    try:
        # 인수 검사 전부터 이전 PASS를 무효화한다.
        (out/"review.json").unlink(missing_ok=True)
        a=p.parse_args()
        source=read(a.source)
        if not isinstance(source,dict): raise ValueError("자료 객체 필요")
        receipt=None
        if source.get("source")=="mcp":
            receipt=read(out/"receipt.json")
            status=read(out/"lookup-status.json")
            if not isinstance(status,dict) or status.get("status")!="success" or not source.get("run_id") or status.get("run_id")!=source["run_id"] or status.get("date")!=source.get("date"):
                raise ValueError("마지막 조회 실패 또는 조회 기록 불일치")
        validate(source,receipt=receipt)
        draft=(out/"briefing-draft.md").read_text(encoding="utf-8")
        check_draft(source,draft)
        print(draft)
        facts=input("사실 검토자 의견과 원본을 확인했습니까? 통과면 PASS: ")=="PASS"
        form=input("형식 검토자 의견과 초안을 확인했습니까? 통과면 PASS: ")=="PASS"
        atomic_write(out/"review.json",{"source_sha256":digest(source),"draft_sha256":hashlib.sha256(draft.encode()).hexdigest(),"facts":"pass" if facts else "fail","format":"pass" if form else "fail"})
        return 0 if facts and form else 2
    except (ValueError,TypeError,KeyError,OSError,EOFError) as e:
        print("검토 중단:",e,file=sys.stderr)
        return 2
if __name__=="__main__":sys.exit(main())
