const $=id=>document.getElementById(id);
try{
 const {SUPABASE_URL,SUPABASE_PUBLIC_KEY}=await import('./config.local.js');
 if(SUPABASE_URL.includes('YOUR-')||SUPABASE_PUBLIC_KEY.includes('YOUR_'))throw Error('교육용 프로젝트 URL과 공개 키를 설정하세요.');
 const {createClient}=await import('https://esm.sh/@supabase/supabase-js@2');
 const db=createClient(SUPABASE_URL,SUPABASE_PUBLIC_KEY);
 const msg=t=>$('message').textContent=t;
 let sessionEpoch=0;
 async function refresh(){
   const request=++sessionEpoch;
   const {data,error}=await db.auth.getSession();if(request!==sessionEpoch)return;
   if(error){msg('세션 오류');return;}
   const active=!!data.session;$('private').hidden=!active;$('logout').hidden=!active;$('login').hidden=active;$('list').replaceChildren();if(!active)$('trial-result').textContent='';
   if(!active){msg('로그인 필요');return;}
   const result=await db.from('training_diary').select('id,content,created_at').order('created_at',{ascending:false});
   if(request!==sessionEpoch)return;
   if(result.error){msg('조회 실패: '+result.error.message);return;}
   for(const item of result.data){const li=document.createElement('li');li.textContent="ID "+item.id+" · "+item.content;$('list').append(li);}
   msg('내 계정 기록 '+result.data.length+'건');
 }
 $('login').addEventListener('submit',async ev=>{ev.preventDefault();let result;try{result=await db.auth.signInWithPassword({email:$('email').value,password:$('password').value});}finally{$('password').value='';}if(result.error)msg('로그인 실패');else await refresh();});
 $('logout').addEventListener('click',async()=>{const result=await db.auth.signOut();if(result.error)msg('로그아웃 실패');else await refresh();});
 $('add').addEventListener('submit',async ev=>{ev.preventDefault();const content=$('content').value.trim();if(!content){msg('가상 기록을 입력하세요.');return;}const result=await db.from('training_diary').insert({content});if(result.error)msg('등록 실패: '+result.error.message);else{$('content').value='';await refresh();}});
 $('trial').addEventListener('submit',async ev=>{
   ev.preventDefault();
   const id=Number($('row-id').value), method=ev.submitter?.value;
   if(!Number.isSafeInteger(id)||id<1||!['update','delete'].includes(method))return;
   const table=db.from('training_diary');
   const q=method==='update'?table.update({content:$('new-content').value}):table.delete();
   const result=await q.eq('id',id).select('id');
   $('trial-result').textContent=result.error?'요청 거부 또는 오류: '+result.error.message:'영향 행 '+result.data.length+'건. 목록에서 다시 확인하세요.';
   await refresh();
 });
 await refresh();
}catch(err){$('message').textContent='설정 확인 필요: 교육용 config.local.js와 네트워크 연결을 확인하세요. 실제 인증은 실행되지 않았습니다.';$('login').querySelector('button').disabled=true;}
