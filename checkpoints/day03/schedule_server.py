from datetime import date
from pathlib import Path
import json
from mcp.server.fastmcp import FastMCP

ROOT=Path(__file__).resolve().parent
mcp=FastMCP("training-schedule")

def load(name): return json.loads((ROOT/"data"/name).read_text(encoding="utf-8"))

@mcp.tool()
def get_schedule(day: str) -> list[dict]:
    '''지정한 날짜의 가상 일정을 조회한다.'''
    if date.fromisoformat(day).isoformat()!=day:
        raise ValueError("YYYY-MM-DD 필요")
    return load("schedule.json").get(day,[])

@mcp.tool()
def list_open_tickets() -> list[dict]:
    '''미완료 가상 이슈만 읽는다.'''
    return [r for r in load("tickets.json") if r["status"]=="open"]

@mcp.resource("training://policy")
def policy() -> str:
    return (ROOT/"docs/policy.md").read_text(encoding="utf-8")

@mcp.prompt()
def briefing(day: str) -> str:
    return f"{day}의 가상 일정 및 미완료 이슈를 조회하여 근거를 기록해 줘. 누락 정보는 추측하지 마."

if __name__=="__main__": mcp.run(transport="stdio")
