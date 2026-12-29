import json, os, sys
from datetime import datetime, timezone
from pathlib import Path

def main():
    try:
        event=json.load(sys.stdin);root=Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[1]).resolve()
        target=(Path(event.get("cwd") or root)/event["tool_input"]["file_path"]).resolve()
        out=root/"output";out.mkdir(exist_ok=True)
        status="기록"
        if target==out/"briefing-draft.md":
            body=target.read_text(encoding="utf-8")
            missing=[k for k in ("일정","미완료","근거","검토") if k not in body]
            status="보완 필요: "+", ".join(missing) if missing else "형식 검사 통과"
        with (out/"audit.jsonl").open("a",encoding="utf-8") as f:
            f.write(json.dumps({"time":datetime.now(timezone.utc).isoformat(),"tool":event.get("tool_name","unknown"),"status":status},ensure_ascii=False)+"\n")
        print(json.dumps({"systemMessage":status,"hookSpecificOutput":{"hookEventName":"PostToolUse","additionalContext":status}},ensure_ascii=False))
        return 0
    except (OSError,ValueError,KeyError,TypeError,RuntimeError,AttributeError):
        print("감사 기록 처리 실패",file=sys.stderr); return 1
if __name__=="__main__": sys.exit(main())
