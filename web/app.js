'use strict';
const el=id=>document.getElementById(id);
let token=null, chatId=crypto.randomUUID(), busy=false;
async function api(path, options={}) {
 const headers={'Content-Type':'application/json',...(token?{'Authorization':`Bearer ${token}`}:{})};
 const res=await fetch(path,{...options,headers});
 let data;try{data=await res.json();}catch{data={detail:'Service unavailable. Try again.'};}
 if(!res.ok){if(res.status===401&&token)resetSession();throw new Error(typeof data.detail==='string'?data.detail:'Request failed. Please try again.');}
 return data;
}
function node(tag,text,cls){const n=document.createElement(tag);n.textContent=text;if(cls)n.className=cls;return n;}
function message(text,who,extra={}){
 const n=node('div',text,`message ${who}`);
 for(const source of extra.sources||[])n.append(node('span',`From: ${source}`,'source'));
 if(extra.ticket)n.append(node('span',`Ticket ${extra.ticket.ticket_id} · ${extra.ticket.status}`,'ticket-result'));
 el('conversation').append(n);el('conversation').scrollTop=el('conversation').scrollHeight;
}
function resetChat(){chatId=crypto.randomUUID();el('conversation').replaceChildren();message('Hello! How can we help you today?','assistant');el('chatError').textContent='';}
function resetSession(){token=null;el('desk').hidden=true;el('loginPanel').hidden=false;el('customerLabel').textContent='';el('last4').value='';resetChat();el('ticketList').replaceChildren();}
async function tickets(){try{const data=await api('/api/tickets');el('ticketList').replaceChildren();if(!data.tickets.length)el('ticketList').append(node('p','No tickets yet.'));for(const t of data.tickets){const card=node('article','','ticket');card.append(node('strong',t.ticket_id),node('span',t.status,'status'),node('p',t.summary));if(t.staff_reply)card.append(node('p',`Staff: ${t.staff_reply}`));el('ticketList').append(card);}}catch(e){el('chatError').textContent=e.message;}}
el('loginForm').addEventListener('submit',async e=>{e.preventDefault();el('loginError').textContent='';const submit=e.target.querySelector('button');submit.disabled=true;try{const d=await api('/api/login',{method:'POST',body:JSON.stringify({customer_id:el('customerId').value.trim(),last4:el('last4').value})});token=d.token;el('last4').value='';el('customerLabel').textContent=d.name;el('loginPanel').hidden=true;el('desk').hidden=false;resetChat();await tickets();el('message').focus();}catch(err){el('loginError').textContent=err.message;}finally{submit.disabled=false;}});
async function send(text){if(!text.trim()||busy||!token)return;busy=true;const current=chatId;el('send').disabled=true;el('human').disabled=true;el('newChat').disabled=true;el('logout').disabled=true;el('typing').hidden=false;el('chatError').textContent='';message(text,'user');try{const d=await api('/api/chat',{method:'POST',body:JSON.stringify({chat_id:current,message:text})});if(token&&current===chatId)message(d.reply,'assistant',d);if(d.ticket)await tickets();}catch(e){el('chatError').textContent=e.message;}finally{busy=false;el('send').disabled=false;el('human').disabled=false;el('newChat').disabled=false;el('logout').disabled=false;el('typing').hidden=true;}}
el('chatForm').addEventListener('submit',e=>{e.preventDefault();const text=el('message').value;if(!text.trim())return;el('message').value='';send(text);});
el('human').addEventListener('click',()=>send('I want to talk to a person.'));
el('newChat').addEventListener('click',resetChat);el('refresh').addEventListener('click',tickets);
el('logout').addEventListener('click',async()=>{try{await api('/api/logout',{method:'POST'});}catch(e){el('loginError').textContent=e.message;}finally{resetSession();}});
