import json
from pathlib import Path
from collections import Counter

def summarize(rows):
    if not isinstance(rows,list): raise ValueError("JSON 배열 필요")
    ids=set(); by_team=Counter(); done_by_team=Counter()
    for row in rows:
        if not isinstance(row,dict) or not {"id","team","title","status"} <= row.keys(): raise ValueError("필수 데이터 누락")
        if type(row["id"]) is not int or not isinstance(row["team"],str) or not row["team"].strip() or not isinstance(row["title"],str) or not row["title"].strip(): raise ValueError("필수 형식 오류")
        if row["id"] in ids: raise ValueError("중복 ID")
        if row["status"] not in {"done","todo"}: raise ValueError("잘못된 상태")
        ids.add(row["id"]); by_team[row["team"]]+=1
        if row["status"]=="done": done_by_team[row["team"]]+=1
    n=len(rows); done=sum(done_by_team.values())
    return {"total":n,"done":done,"rate":100*done/n if n else 0,"teams":{t:(by_team[t],done_by_team[t]) for t in by_team}}

if __name__=="__main__":
    rows=json.loads((Path(__file__).parent/"public/tasks.json").read_text(encoding="utf-8"))
    result=summarize(rows)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    assert (result["total"],result["done"],result["rate"])==(5,3,60)
    assert result["teams"]=={"운영":(2,2),"기획":(1,0),"품질":(2,1)}
    print("기준 자료 검증 통과")
