export function validate(rows) {
  if (!Array.isArray(rows)) throw new Error('JSON 배열이 필요합니다.');
  const ids = new Set();
  for (const r of rows) {
    if (!r || !Number.isInteger(r.id) || typeof r.team !== 'string' || !r.team.trim() || typeof r.title !== 'string' || !r.title.trim()) throw new Error('필수 데이터 또는 형식 오류');
    if (ids.has(r.id)) throw new Error('중복 ID: ' + r.id);
    if (!['done','todo'].includes(r.status)) throw new Error('지원하지 않는 상태: ' + r.status);
    ids.add(r.id);
  }
  return rows;
}
export function summarize(rows, team='') {
  validate(rows);
  const selected=rows.filter(r=>!team || r.team===team);
  const done=selected.filter(r=>r.status==='done').length;
  return {total:selected.length,done,open:selected.length-done,rate:selected.length?done/selected.length*100:0};
}
export function visible(rows,team='',only=false){
  validate(rows);
  return rows.filter(r=>(!team||r.team===team)&&(!only||r.status==='done'));
}
