const $=id=>document.getElementById(id);
function list(target,rows,key){
  target.replaceChildren();
  for(const row of rows){
    const li=document.createElement('li'),tag=document.createElement('span'),title=document.createElement('span');
    tag.className='tag';tag.textContent=row[key];title.textContent=row.title;li.append(tag,title);target.append(li);
  }
  if(!rows.length){const li=document.createElement('li');li.textContent='해당 항목 없음';target.append(li);}
}
try{
  const res=await fetch('./briefing.json');if(!res.ok)throw new Error('HTTP '+res.status);
  const x=await res.json();
  if(!x || typeof x.date!=='string'||!Array.isArray(x.schedule)||!Array.isArray(x.issues)||!['mcp','demo'].includes(x.source)||typeof x.review!=='string')throw new Error('자료 형식 오류');
  if(!x.schedule.every(r=>r&&typeof r.time==='string'&&typeof r.title==='string')||!x.issues.every(r=>r&&typeof r.id==='string'&&typeof r.title==='string'&&r.status==='open'))throw new Error('필수 항목 누락');
  $('date').textContent=x.date;$('schedule-count').textContent=x.schedule.length;$('issue-count').textContent=x.issues.length;
  $('source').textContent=x.source==='demo'?'예시':'MCP 기록'; $('review').textContent=x.review;
  $('evidence').textContent=x.source==='demo'?'출처: 가상 예시 파일 briefing.json (실제 조회 아님)':'출처: 작성자가 MCP 조회 기록으로 제공한 공개용 briefing.json; 원본 기록과 별도 대조 필요';
  list($('schedule'),x.schedule,'time');list($('issues'),x.issues,'id');$('message').textContent='교육 자료 표시 완료';
}catch(e){$('message').textContent='데이터 읽기 실패: '+e.message;$('message').className='error';}
