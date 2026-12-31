const cors={'Cache-Control':'no-store'}
const key = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!
const table = Deno.env.get('SUPABASE_URL')+'/rest/v1/quote_requests'
const auth = {apikey:key,Authorization:'Bearer '+key,'Content-Type':'application/json'}
const reply = (status:number) => Response.json({ok:status===200},{status,headers:cors})

Deno.serve(async req=>{
 const token=req.headers.get('x-quote-token')||''
 const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(token))),b=>b.toString(16).padStart(2,'0')).join('')
 if(hash!=='d4a130486a36eb466c1126413dc72840feb3ff51a9825ac2b706603d6029ce94')return reply(403)
 if(req.method!=='POST'||!req.headers.get('content-type')?.startsWith('application/json')) return reply(405)
 try {
  if(Number(req.headers.get('content-length'))>6000)return reply(413)
  const raw=await req.text()
  if(raw.length>5000)return reply(413)
  const data=JSON.parse(raw)
  if(!data||data.website)return reply(400)
  const field=(k:string)=>typeof data[k]==='string'?data[k].trim():''
  const id=field('id'),name=field('name'),email=field('email'),phone=field('phone'),service=field('service'),postcode=field('postcode'),request=field('request')
  // A browser report is not proof of inbox delivery. Only allow one report per new quote.
  if(data.browserNotification){
   const status=field('browserNotification')
   if(!/^[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/.test(id)||!['accepted','failed','activation_required'].includes(status))return reply(400)
   const since=new Date(Date.now()-600000).toISOString()
   const result=await fetch(table+'?id=eq.'+id+'&notification_status=eq.pending&created_at=gte.'+encodeURIComponent(since),{
    method:'PATCH',headers:auth,body:JSON.stringify({notification_status:status,notified_at:status==='accepted'?new Date():null,notification_error:status==='accepted'?null:'Browser did not confirm provider acceptance'})
   })
   return reply(result.ok?200:503)
  }
  if(!/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/.test(id)||
    !name||name.length>60||/[\r\n<>]/.test(name)||!request||request.length>430||
    !/^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+$/.test(email)||email.length>254||
    !/^\+?[\d ()-]{7,22}$/.test(phone)||phone.length>22||!/^\d{7,15}$/.test(phone.replace(/\D/g,''))||
    !/^(?:[A-PR-UWYZ][A-HK-Y]?\d[A-Z0-9]?|GIR) \d[ABD-HJLNP-UW-Z]{2}$/.test(postcode)||
    !['plumbing','electrical','drainage','bathrooms','building','multiple','other'].includes(service))return reply(400)
  const ip=req.headers.get('x-visitor')?.split(',')[0].trim()||'unknown'
  const digest=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(key+new Date().toISOString().slice(0,10)+ip))
  const source_hash=btoa(String.fromCharCode(...new Uint8Array(digest)))
  const row={notification_status:"pending",id,name,email,phone,service,postcode,request,source_hash}
  const saved=await fetch(table,{method:'POST',headers:auth,body:JSON.stringify(row)})
  if(saved.status===409){
   const existing=await fetch(table+'?id=eq.'+id,{headers:auth})
   const prior=(await existing.json())[0]
   return reply(prior&&[ 'name','email','phone','service','postcode','request' ].every(k=>prior[k]===data[k])?200:409)
  }
  if(!saved.ok)return reply(saved.status===429?429:503)
  await saved.text()
  return reply(200)
 }catch(e){return reply(e instanceof SyntaxError?400:503)}
})
