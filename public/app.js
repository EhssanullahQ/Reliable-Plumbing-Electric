'use strict';
const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
const header = $('header');
const menu = $('.hamb');
const search = $('#search');
const query = $('#query');
function show(btn,on) {
  btn.setAttribute('aria-expanded',String(on));
  if(btn===menu) header.classList.toggle('expanded',on);
  else btn.nextElementSibling.hidden=!on;
}
function closeGroups() {
  $$('.trade[aria-expanded=true]').forEach(btn=>show(btn,false));
}
function closeMenus() {
  closeGroups(); show(menu,false);
}
menu.addEventListener('click',()=>{
  const open=menu.getAttribute('aria-expanded')==='true';
  closeMenus(); show(menu,!open);
});
$$('.trade').forEach(btn=> {
  btn.addEventListener('click',()=>{
    const open=btn.getAttribute('aria-expanded')==='true';
    closeGroups(); show(btn,!open);
    if(!open && header.classList.contains('expanded')) btn.scrollIntoView({block:'nearest'});
  });
  btn.parentElement.addEventListener('focusout',e=>{
    if(e.relatedTarget && !btn.parentElement.contains(e.relatedTarget)) show(btn,false);
  });
  if(location.pathname===btn.nextElementSibling.querySelector('a').pathname) btn.classList.add('current');
});
document.addEventListener('click',e=>{
  if(!header.contains(e.target)||e.target.closest('a'))closeMenus();
  else if(!e.target.closest('.group'))closeGroups();
});
document.addEventListener('keydown',e=>{
 if(e.key!=='Escape')return;
 if(search.open){e.preventDefault();search.close();return;}
 const active=$('.trade[aria-expanded=true]');
 if(active){closeGroups();active.focus();}
 else if(header.classList.contains('expanded')) {closeMenus();menu.focus();}
});
header.addEventListener('focusout',e=>{if(e.relatedTarget&&!header.contains(e.relatedTarget))closeMenus();});
matchMedia('(max-width: 1020px)').addEventListener('change',closeMenus);
function results(){
 const terms=query.value.toLowerCase().trim().replace(/prices?/g,'pric').replace(/leaks/g,'leak').replace(/electricians?/g,'electric').replace(/plumbers?/g,'plumb').split(/\s+/);
 const matches=siteIndex.filter(([path,title,body])=>terms.every(t=>(path+' '+title+' '+body).toLowerCase().includes(t)));
 const list=$('.matches'); list.replaceChildren();
 const empty=!query.value.trim();
 $('#count').textContent=empty?'Popular services':matches.length?matches.length+(matches.length===1?' result':' results'):'No matches. Try another word or contact us.';
 (empty?matches.slice(0,5):matches.length?matches:[['/contact/','Contact us']]).forEach(([url,title])=>{
   const a=document.createElement('a');a.href=url;a.textContent=title;
   a.addEventListener('click',()=>search.close());list.append(a);
 });
}
$$('.lookup').forEach(b=>b.addEventListener('click',()=>{closeMenus();query.value='';results();search.showModal();query.focus();}));
query.addEventListener('input',results);
query.addEventListener('keydown',e=>{if(e.key==='Enter'&&$('.matches a'))$('.matches a').click()});
$('.dialogtop button').onclick=()=>search.close();
search.addEventListener('click',e=>{if(e.target===search){
 const r=search.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)search.close();
}});
const postcode = s => {
 const p=s.toUpperCase().replace(/\s+/g,'');
 if(!/^(?:[A-PR-UWYZ][A-HK-Y]?\d[A-Z0-9]?|GIR)\d[ABD-HJLNP-UW-Z]{2}$/.test(p))return '';
 return p.slice(0,-3)+' '+p.slice(-3);
};
function valid(input,value,error){
 input.setCustomValidity(value?'':error);
 input.oninput=()=>input.setCustomValidity('');
 if(!value)input.reportValidity();
 return !!value;
}
if($('#postcode')){
 const inp=$('#postcode input'),output=$('#area-result');
 inp.addEventListener('input',()=>output.replaceChildren());
 $('#postcode').onsubmit=e=>{
  e.preventDefault();
  const p=postcode(inp.value);
  if(!valid(inp,p,'Enter a full UK postcode, for example HA8 6LE.'))return;
  inp.value=p;
  const code=p.split(' ')[0],home=code==='HA8';
  output.textContent=home?'HA8 is our home area. Contact us to arrange a visit. ':'Please call us to check availability in '+code+'. ';
  const a=document.createElement('a');a.className='textlink';
  a.textContent=home?'Request a quote':'Call 07866 311329';a.href=home?'/quote/':'tel:+447866311329';output.append(a);
  if(home)a.href='/quote/#area=HA8';
 };
}
const form=$('#quote');
if(form){
 form.hidden=false;
 const params=new URLSearchParams(location.search), service=$('#service'), task=$('#task'), phone=$('#number'), nameInput=$('#client'), post=$('#post'), review=$('#review');
 const key=params.get('service'),job=params.get('job');
 if([...service.options].some(o=>o.value===key))service.value=key;
 if(job!==null&&/^\d+$/.test(job)&&Object.hasOwn(jobNames,key)&&jobNames[key][job])task.value=jobNames[key][job];
 if(location.hash==='#area=HA8')post.value='HA8 ';
 let editTitle=task.value;
 service.addEventListener('change',()=>{if(task.value===editTitle)task.value='';});
 const mail=$('#sendmail'),sms=$('#sendtext'),mailTo=mail.getAttribute('href'),smsTo=sms.getAttribute('href');
 form.addEventListener('submit',e=>{
  e.preventDefault();
  const p=postcode(post.value),phoneText=phone.value.trim();
  if(!valid(post,p,'Enter a full UK postcode, for example HA8 6LE.')||
    !valid(task,task.value.trim(),'Tell us what work you need.')||
    !valid(nameInput,nameInput.value.trim(),'Please enter your name.')||
    !valid(phone,!phoneText||(/^\+?[\d\s()-]+$/.test(phoneText)&&/^\d{7,15}$/.test(phoneText.replace(/\D/g,''))),'Enter a phone number or leave this blank.'))return;
  post.value=p;
  const category=service.selectedOptions[0].text;
  const scope = ({other:'this work',multiple:'this project',electrical:'electrical work',bathrooms:'bathroom work'})[service.value]||category.toLowerCase();
  const msg=['Hello Reliable,','Please could you quote for '+scope+' in '+p+'?',task.value.trim(),'Please confirm availability and any visit charge.',nameInput.value.trim(),phoneText].filter(Boolean).join('\n');
  $('#draft').textContent=msg;
  mail.href=mailTo+'?subject='+encodeURIComponent('Quote request – '+category)+'&body='+encodeURIComponent(msg);
  sms.href=smsTo+(/iPhone|iPad|iPod/.test(navigator.userAgent)?'&':'?')+'body='+encodeURIComponent(msg);
  form.hidden=true;review.hidden=false;$('#copyresult').textContent='';$('#review h2').focus();
 });
 $('#edit').onclick=()=>{review.hidden=true;form.hidden=false;task.focus();};
 $('#copy').onclick=async()=>{
  try{await navigator.clipboard.writeText($('#draft').textContent);$('#copyresult').textContent='Message copied.';}
  catch{const r=document.createRange();r.selectNodeContents($('#draft'));getSelection().removeAllRanges();getSelection().addRange(r);$('#copyresult').textContent='Use Copy on the selected message.';}
 };
}
