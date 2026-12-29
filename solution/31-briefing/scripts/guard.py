import json, os, sys
from pathlib import Path

def main():
    try:
        event=json.load(sys.stdin)
        path=event["tool_input"]["file_path"]
        if not isinstance(path,str) or not path: raise ValueError("경로 필요")
        root=Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[1]).resolve()
        cwd=Path(event.get("cwd") or root)
        target=(cwd/path).resolve()
        if target in {root/"output"/name for name in ("receipt.json","source.json","review.json","approval.jsonl","lookup-status.json")}:
            print("사람 또는 독립 검산 스크립트 전용 기록",file=sys.stderr); return 2
        for folder in ("protected","data","public","scripts"):
            blocked=(root/folder).resolve()
            if target==blocked or blocked in target.parents:
                print("교육용 보호 경로 변경 차단: "+folder,file=sys.stderr); return 2
        if root != target and root not in target.parents:
            print("프로젝트 외부 변경 차단",file=sys.stderr); return 2
        return 0
    except (OSError,ValueError,KeyError,TypeError,RuntimeError,AttributeError):
        print("도구 입력 검증 실패",file=sys.stderr); return 2
if __name__=="__main__": sys.exit(main())
