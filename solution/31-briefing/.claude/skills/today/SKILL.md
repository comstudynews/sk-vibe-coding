---
name: today
description: 지정 날짜의 가상 일정과 미완료 업무를 조회하여 브리핑 초안을 작성한다
disable-model-invocation: true
---
# 일일 업무 브리핑

$ARGUMENTS를 YYYY-MM-DD 날짜로 검토하고 없거나 잘못되면 먼저 질문한다.
1. training-schedule의 get_schedule과 list_open_tickets를 호출한다. 조회 실패 시 중단하고 오류를 알린다. 미완료 이슈는 날짜와 무관한 현재 가상 목록이다.
2. 사람에게 독립 검산용 `python scripts/collect.py YYYY-MM-DD` 실행을 요청한다(가상환경 Python). 생성된 output/source.json이 output/receipt.json의 data와 같은지 확인하고 실제 호출 결과의 날짜·일정·이슈와 대조한다. 불일치하면 중단한다. AI가 조회 기록을 임의로 생성하거나 수정하지 않는다.
3. output/briefing-draft.md에 날짜, 일정, 미완료 이슈, 근거, 검토 상태를 작성한다. 원본 제목과 건수를 보존한다. 다음 양식을 사용하되 빈 줄과 줄 끝 공백, 일반 목록 기호는 허용한다. 항목·순서·내용은 그대로 유지: # 업무 브리핑 YYYY-MM-DD, ## 일정 (N건), 각 줄 - HH:MM 제목, ## 미완료 이슈 (N건), 각 줄 - ID 제목, ## 근거 다음 줄 독립 MCP 조회 기록, ## 검토 다음 줄 사람 검토 대기. 빈 목록은 - 해당 항목 없음. 다른 설명은 채팅에 제시하고 초안에 덧붙이지 않는다.
4. briefing-reviewer와 format-reviewer에게 각각 읽기 중심 역할로 위임하고 의견을 취합한다. 반려 또는 미실행이면 통과로 표시하지 않는다.
5. 사람에게 결과와 공개 범위를 보여 주고 멈춘다. 사람이 별도로 record_review.py, publish.py를 직접 실행한다. 사용자 승인 없이 공개 파일 생성, git push, 배포는 하지 않는다.
