const origin='https://reliable-plumbing-electric.pages.dev'
const endpoint='https://cqecbvbllkhiboywnmia.supabase.co/functions/v1/quote-request'
const reply=status=>Response.json({ok:status===200},{status,headers:{'Cache-Control':'no-store'}})
export async function onRequestPost({request,env}) {
 if(request.headers.get('Origin')!==origin||!env.QUOTE_TOKEN)return reply(403)
 if(!request.headers.get('Content-Type')?.startsWith('application/json'))return reply(415)
 if(Number(request.headers.get('content-length')||99999)>6000)return reply(413)
 const headers={'Content-Type':'application/json','X-Quote-Token':env.QUOTE_TOKEN,'X-Visitor':request.headers.get('CF-Connecting-IP')||'unknown'}
 const call=body=>fetch(endpoint,{method:'POST',headers,body,signal:AbortSignal.timeout(10000)})
 const stored=await call(await request.text())
 if(!stored.ok)return reply(stored.status)
 const {quote}=await stored.json()
 if(!quote)return reply(200)
 const {id,name,email,phone,postcode,service,request:details}=quote
 let status='failed',error=''
 try{
  const r=await fetch('https://formsubmit.co/ajax/moqim-qayumi@hotmail.com',{
   method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json',Origin:origin,Referer:origin+'/quote/'},
   body:JSON.stringify({_subject:'Reliable quote request - '+service+' - '+id.slice(0,8),_url:origin+'/quote/',name,email,phone,postcode,service,request:details,reference:id}),
   signal:AbortSignal.timeout(9000)})
  error='HTTP '+r.status
  const result=await r.json()
  error+=' '+String(result.message||'').slice(0,100)
  if(/activat|confirm your email/i.test(result.message||''))status='activation_required'
  else if(r.ok&&String(result.success)==='true')status='accepted'
 }catch(e){if(!error)error=String(e).slice(0,140);console.warn('Quote email transport failure')}
 const saved=await fetch(endpoint,{method:'PATCH',headers,body:JSON.stringify({id,status,error}),signal:AbortSignal.timeout(5000)}).catch(()=>null)
 if(!saved?.ok)console.warn('Notification status unavailable')
 return reply(200)
}
