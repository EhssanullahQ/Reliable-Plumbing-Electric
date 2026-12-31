const origins=new Set([
 'https://reliable-plumbing-electric.pages.dev',
 'https://reliableplumbingelectric.co.uk',
 'https://www.reliableplumbingelectric.co.uk'
])
const endpoint='https://cqecbvbllkhiboywnmia.supabase.co/functions/v1/quote-request'
const reply=status=>Response.json({ok:status===200},{status,headers:{'Cache-Control':'no-store'}})
export async function onRequestPost({request,env}) {
 if(!origins.has(request.headers.get('Origin'))||!env.QUOTE_TOKEN)return reply(403)
 if(!request.headers.get('Content-Type')?.startsWith('application/json'))return reply(415)
 if(Number(request.headers.get('content-length')||99999)>6000)return reply(413)
 const headers={'Content-Type':'application/json','X-Quote-Token':env.QUOTE_TOKEN,'X-Visitor':request.headers.get('CF-Connecting-IP')||'unknown'}
 const call=body=>fetch(endpoint,{method:'POST',headers,body,signal:AbortSignal.timeout(10000)})
 const stored=await call(await request.text())
 if(!stored.ok)return reply(stored.status)
 return reply(200)
}
