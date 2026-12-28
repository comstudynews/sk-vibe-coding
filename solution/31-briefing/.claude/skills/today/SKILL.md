---
name: today
description: 지정 날짜의 가상 일정과 미완료 업무를 조회하여 브리핑 초안을 작성한다
disable-model-invocation: true
---
# 일일 업무 브리핑

$ARGUMENTS를 YYYY-MM-DD 날짜로 검토하고 없거나 잘못되면 먼저 질문한다.
1. training-schedule의 get_schedule과 list_open_tickets를 호출한다. 조회 실패 시 중단하고 오류 내용을 알린다.
2. output/source.json에 date, schedule, issues, source("mcp"), note(실제 도구 호출 근거)를 기록한다. 도구가 실패했다면 source를 mcp로 기록하지 않는다.
3. output/briefing-draft.md에 날짜, 일정, 미완료 이슈, 근거, 검토 상태를 작성한다.
4. briefing-reviewer와 format-reviewer에게 각각 위임하여 의견을 취합한다. 수정이 필요하면 사람에게 알려 준다.
5. 결과와 공개 범위를 보여 준 후 작업을 멈춘다. 사용자 승인 없이 공개 파일 생성, git push, 배포는 하지 않는다. 사람이 검토 후 별도의 publish 스크립트를 직접 실행한다.
