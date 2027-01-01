import {validate,summarize,visible} from './model.mjs';
const $=id=>document.getElementById(id);
let data=[];
function element(tag,value,cls){
  const e=document.createElement(tag); e.textContent=value; if(cls)e.className=cls; return e;
}
function render(){
  const s=summarize(data,$('team').value), shown=visible(data,$('team').value,$('only').checked);
  $('total').textContent=s.total; $('done').textContent=s.done; $('open').textContent='미완료 '+s.open+'건';
  $('rate').textContent=s.rate.toFixed(1)+'%'; $('progress').value=s.rate;
  $('visible-count').textContent=shown.length+'건 표시'; $('rows').replaceChildren();
  for(const r of shown){
    const tr=document.createElement('tr');
    for(const v of [r.id,r.team,r.title])tr.append(element('td',v));
    tr.append(element('td',r.status==='done'?'완료':'미완료',r.status)); $('rows').append(tr);
  }
  $('empty').hidden=shown.length>0;
  $('teams').replaceChildren();
  for(const team of [...new Set(data.map(x=>x.team))].sort()){
    const a=summarize(data,team),row=element('div','','team-row'),bar=document.createElement('progress');
    bar.max=100;bar.value=a.rate;bar.setAttribute('aria-label',team+' 완료율');
    row.append(element('span',team),bar,element('span',a.done+'/'+a.total));$('teams').append(row);
  }
}
$('team').addEventListener('change',render);$('only').addEventListener('change',render);
try{
  const res=await fetch('./tasks-missing.json'); if(!res.ok)throw new Error('HTTP '+res.status);
  data=validate(await res.json());
  for(const t of [...new Set(data.map(x=>x.team))].sort())$('team').add(new Option(t,t));
  render(); $('message').textContent='데이터 검증 완료';
}catch(e){
  $('message').textContent='데이터 읽기 실패: '+e.message;$('message').className='error';
  $('team').disabled=true;$('only').disabled=true;
}
