"""사실/형식 검토자 의견 확인 후 사람이 실행하는 교육용 기록 도구."""
import argparse, hashlib, sys
from publish import ROOT,read,digest,atomic_write,check_draft
def main():
    p=argparse.ArgumentParser();p.add_argument("source");a=p.parse_args()
    from pathlib import Path
    source=read(Path(a.source));out=ROOT/"output"
    draft=(out/"briefing-draft.md").read_text(encoding="utf-8")
    (out/"review.json").unlink(missing_ok=True)
    try: check_draft(source,draft)
    except ValueError as e:
        print(e);return 2
    print(draft)
    facts=input("사실 검토자 의견과 원본을 확인했습니까? 통과면 PASS: ")=="PASS"
    form=input("형식 검토자 의견과 초안을 확인했습니까? 통과면 PASS: ")=="PASS"
    atomic_write(out/"review.json",{"source_sha256":digest(source),"draft_sha256":hashlib.sha256(draft.encode()).hexdigest(),"facts":"pass" if facts else "fail","format":"pass" if form else "fail"})
    return 0 if facts and form else 2
if __name__=="__main__":sys.exit(main())
