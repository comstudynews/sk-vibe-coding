"""독립 MCP 클라이언트: 가상 자료 조회 기록. 강의용이며 위변조 방지 서명이 아니다."""
import argparse, asyncio, hashlib, json, sys, uuid
from datetime import datetime, timezone
from publish import atomic_write
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def digest(data):
    return hashlib.sha256(json.dumps(data,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()).hexdigest()

async def collect(day):
    if date.fromisoformat(day).isoformat()!=day:
        raise ValueError("YYYY-MM-DD 필요")
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    params=StdioServerParameters(command=sys.executable,args=[str(ROOT/"schedule_server.py")])
    async with stdio_client(params) as (read,write):
        async with ClientSession(read,write) as session:
            await session.initialize()
            async def call(name,args):
                result=await session.call_tool(name,args)
                if result.isError: raise RuntimeError(name+" 조회 실패")
                structured=result.structuredContent
                if isinstance(structured,dict) and isinstance(structured.get("result"),list):
                    return structured["result"]
                rows=[]
                for content in result.content:
                    if content.type!="text": raise ValueError("지원하지 않는 결과")
                    value=json.loads(content.text)
                    rows.extend(value if isinstance(value,list) else [value])
                return rows
            return {"date":day,"schedule":await call("get_schedule",{"day":day}),
                    "issues":await call("list_open_tickets",{}),"source":"mcp",
                    "note":"독립 stdio MCP 조회: get_schedule, list_open_tickets"}

def main():
    p=argparse.ArgumentParser();p.add_argument("day",help="YYYY-MM-DD")
    # 도움말 조회는 실행 시도가 아니다.
    if sys.argv[1:] in (["-h"],["--help"]):
        p.parse_args()
    out=ROOT/"output";out.mkdir(exist_ok=True)
    # 인수 검사 전부터 이전 조회·승인을 무효화한다.
    # 공개된 파일은 그대로 유지한다.
    atomic_write(out/"lookup-status.json",{"status":"pending","date":None})
    for name in ("receipt.json","source.json","review.json"):
        (out/name).unlink(missing_ok=True)
    try:
        a=p.parse_args()
    except SystemExit:
        atomic_write(out/"lookup-status.json",{"status":"failed","date":None})
        raise
    atomic_write(out/"lookup-status.json",{"status":"pending","date":a.day})
    try:
        result=asyncio.run(collect(a.day))
    except (Exception, KeyboardInterrupt):
        atomic_write(out/"lookup-status.json",{"status":"failed","date":a.day})
        print("조회 실패: YYYY-MM-DD 날짜와 MCP 연결을 확인하세요. 이전 기록으로 공개할 수 없습니다.",file=sys.stderr)
        return 2
    result["run_id"]=uuid.uuid4().hex
    result["collected_at"]=datetime.now(timezone.utc).isoformat()
    receipt={"tools":["get_schedule","list_open_tickets"],"data":result,"sha256":digest(result)}
    (out/"receipt.json").write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding="utf-8")
    (out/"source.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    atomic_write(out/"lookup-status.json",{"status":"success","date":a.day,"run_id":result["run_id"]})
    print("MCP 조회 성공:",a.day,len(result["schedule"]),len(result["issues"]))
if __name__=="__main__": raise SystemExit(main())
