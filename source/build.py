from pathlib import Path
from html import escape as esc
from content import *
from icons import *
import json, re
out=Path(__file__).resolve().parents[1] / 'public'
tel='07866 311329'
num='+447866311329'
email='moqim-qayumi@hotmail.com'
company='Reliable Plumbing & Electric Ltd'
address='7 Pembury Road, Tottenham, London, N17 6SR'
registered='Liberty House, 30 Whitchurch Lane, Edgware, HA8 6LE'
register='https://find-and-update.company-information.service.gov.uk/company/16419256'
out.joinpath('assets/mark.svg').write_text(mark,encoding='utf-8')
logo=f'<a href="/" class="brand" aria-label="Reliable Plumbing and Electric home">{mark}<span>Reliable<small>PLUMBING &amp; ELECTRIC</small></span></a>'
def link(path,name,cl=''):
 return f'<a href="{path}" class="{cl}">{name}</a>'
def call(label=tel,cl='btn'):
 return link('tel:'+num,i('phone')+label,cl)
def quote(k='',j='',label='Request a quote',cl='btn'):
 return link('/quote/'+(('?service='+k) if k else '')+(('&amp;job='+str(j)) if j!='' else ''),label,cl)
def picture(k,alt='',lazy=True):
 return f'<img src="/assets/{k}.webp" width="619" height="408" alt="{alt}" '+('loading="lazy"' if lazy else '')+'>'
def slug(value):
 return re.sub('[^a-z0-9]+','-',value.lower()).strip('-')
def h1(s):return f'<h1>{s}<span class="dot">.</span></h1>'
def ey(s):return f'<span class="ey">{s}</span>'
def faqs(pairs=general_faq):
 return f'<section class="wrap block faq"><div>{ey("Good to know")}<h2>Common questions</h2>{link("/contact/","Ask us a question","textlink")}</div><div>'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in pairs)+'</div></section>'
nav=[('about','About us'),('areas','Areas we cover'),('pricing','Pricing'),('contact','Contact')]
aux=''.join(link('/'+k+'/',v) for k,v in nav)
urgent=link('/emergency/',i('alert')+'Emergency help','urgent')
search=f'<button aria-label="Search the site" class="lookup" aria-haspopup="dialog">{i("search")}</button>'
menus=''
for k,(name,title,desc,jobs,faq) in trades.items():
 links=''.join(link(f'/{k}/#{slug(j)}',j) for j,*_ in jobs)
 menus+=f'''<div class="group"><button type="button" class="trade" aria-expanded="false" aria-controls="list-{k}">{i(k)}{name}{i("chevron")}</button>
 <div class="panel" id="list-{k}" hidden><div class="wrap panelin"><div>{ey('Our services')}<h2>{name}</h2>{link('/'+k+'/','Explore '+name.lower(),'textlink')}</div><div class="jobnav">{links}</div>{picture(k)}</div></div></div>'''
header=f'''<a href="#main" class="skip">Skip to content</a><header><div class="wrap head">{logo}<nav aria-label="Company" class="aux">{aux}</nav>
<div class="actions">{call(tel,"headcall")}{quote(label=i("calendar")+"Request a quote")}</div>
<div class="mobile">{search}<button class="hamb" type="button" aria-expanded="false" aria-controls="trades" aria-label="Menu">{i("menu")}{i("close")}</button></div></div>
<nav id="trades" aria-label="Services"><div class="wrap navin">{menus}{urgent}{search}<div class="maux">{aux}{quote()}</div></div></nav></header>'''
trade_links=''.join(link('/'+k+'/',x[0]) for k,x in trades.items())
bottom=f'''<section class="base"><div class="wrap"><h2>Let’s talk about your job.</h2><div>{call()}{quote(cl='btn outline')}</div></div></section>'''
footer=f'''<footer><div class="wrap foot"><div>{logo}{call(tel,"footcall")}{link('mailto:'+email,email)}</div><div><b>Our services</b>{trade_links}</div><div><b>Company</b>{aux}{link('/business/','Landlords & businesses')}</div><div><b>Customer care</b>{link('/quote/','Request a quote')}{link('/emergency/','Emergency help')}{link('/support/','Aftercare & complaints')}{link('/terms/','Terms & cancellations')}{link('/privacy/','Privacy & cookies')}{link('/accessibility/','Accessibility')}</div></div>
<div class="wrap legal"><div>© 2026 {esc(company)}. Registered in England and Wales. Company number {link(register,'16419256')}.<br>Correspondence: {address}.<br>Registered office: {registered}.</div><a href="#top">Back to top</a></div></footer>
<div class="dock">{call('Call now','btn outline')}{quote()}</div>
<dialog aria-labelledby="searchtitle" id="search"><div class="dialogtop"><h2 id="searchtitle">Find a service</h2><button aria-label="Close search">{i('close')}</button></div>
<label class="find">{i('search')}<input id="query" type="search" aria-label="Search services and pages" placeholder="Try leaks, rewiring or prices" autocomplete="off"></label><p id="count" role="status"></p><div class="matches"></div></dialog>'''
pages={}
def page(k,title,desc,content,cta=True):
 path=out/k
 path.mkdir(exist_ok=True)
 pages[k]=[title,desc]
 display_footer=footer
 display_header=header
 if k in ('quote','emergency'):
  display_footer=footer.replace('class="dock"','class="dock" hidden')
  if k=='quote':
   display_header=header.replace('/quote/','#request')
   display_footer=display_footer.replace('/quote/','#request')
 doc=f'''<!doctype html><html lang="en-GB" id="top"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
 <title>{esc(title)} | {esc(company)}</title><meta name="description" content="{esc(desc,quote=True)}">
 <meta name="theme-color" content="#081f40"><meta name="referrer" content="no-referrer"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; object-src 'none'; base-uri 'none'; form-action 'self'">
 <link rel="icon" href="/assets/mark.svg"><link rel="preload" href="/assets/DMSans_700Bold.woff" as="font" type="font/woff" crossorigin>
 <link rel="stylesheet" href="/style.css"><script defer src="/app.js"></script></head>
 <body>{display_header}<main id="main">{content}</main>{bottom if cta else ''}{display_footer}</body></html>'''
 (path/'index.html').write_text(doc,encoding='utf-8')
def selection(first='Select a service'):
 return f'<option value="">{first}</option>'+''.join(f'<option value="{k}">{t[0]}</option>' for k,t in trades.items())+'<option value="multiple">Several trades</option><option value="other">Something else</option>'
def area():
 return f'''<div class="local"><div class="wrap split">{picture("edgware","A leafy residential street in North London")}<div>{ey("Areas we cover")}<h2>Serving Edgware<br>and nearby areas.</h2>
 <p>Enter a postcode to see whether you’re in our home area or need to check with the team.</p>
 <form id="postcode"><label class="find">{i('pin')}<input aria-label="UK postcode" required maxlength="10" autocomplete="postal-code" placeholder="Enter postcode"></label><button class="btn">Check area</button></form><div id="area-result" aria-live="polite"></div></div></div></div>'''
def cards():
 return '<div class="cards">'+''.join(f'<a class="card" href="/{k}/">{picture(k)}<h3>{i(k)}{x[0]}</h3></a>' for k,x in trades.items())+'</div>'
benefits=[('award','Nearly 20 years','Combined experience'),('pin','Serving Edgware','And North London'),('team','One local team','Five trades covered'),('doc','Clear pricing','Agree costs before work')]
band='<div class="benefits"><div class="wrap">'+''.join(f'<div>{i(icon)}<span><strong>{a}</strong>{b}</span></div>' for icon,a,b in benefits)+'</div></div>'
hero=f'''<section class="hero"><img class="heroimg" src="/assets/reliable.webp" alt="Illustration of a Reliable tradesperson outside a London home" width="1983" height="793" fetchpriority="high">
<div class="wrap"><div class="copy"><div class="location">{i("pin")}Edgware &amp; North London</div>
{h1("Your local plumbers<br>&amp; electricians")}
<p>From urgent repairs to full renovations, we look after local homes and businesses.</p>
<form action="/quote/" class="finder"><label>{i("tools")}<select aria-label="What do you need help with?" name="service">{selection("I need help with…")}</select>{i("chevron")}</label><button class="btn">Get a quote</button></form></div></div></section>'''
page('', 'Plumbers & Electricians in Edgware and North London','Contact Reliable Plumbing & Electric in Edgware for plumbing, electrical repairs, drainage, bathroom fitting and building work. Call 07866 311329 or request a quote.',
hero+band+f'''<section class="wrap block services"><h2>How can we help<span class="dot">?</span></h2>{cards()}
<p>Managing a property? {link('/business/','Services for landlords and businesses','textlink')}</p></section>'''+area()+faqs())
def intro(tag,title,desc,photo='',cta='',crumb=''):
 return f'''<section class="intro"><div class="wrap {'split' if photo else ''}"><div><div class="crumb"><a href="/">Home</a> / {crumb or tag}</div>{h1(title)}<p>{desc}</p>{cta}</div>{picture(photo,'',False) if photo else ''}</div></section>'''
def buttons(k=''):return f'<div class="buttons">{call()}{quote(k,cl="btn outline")}</div>'
for k,(name,title,desc,jobs,questions) in trades.items():
 tiles=''.join(f'''<article id="{slug(n)}"><h3>{n}</h3><p>{d}</p><p><b>{q}</b></p>{quote(k,pos,"Get a quote","textlink")}</article>''' for pos,(n,d,q) in enumerate(jobs))
 page(k,title+' in Edgware',desc,intro(name,title,desc,k,buttons(k))+f'''<section class="wrap block jobs">{ey(name)}<h2>What do you need help with?</h2><div class="tiles">{tiles}</div></section>
 <section class="stripe"><div class="wrap"><h2>Need urgent help?</h2><p>Call to check availability. If there’s a risk to life, call 999.</p>{link('/emergency/','Emergency contacts','btn')}</div></section>'''+faqs(questions+[general_faq[1],general_faq[0]]))
def copyblock(blocks):
 return '<div class="reading">'+''.join(f'<section><h2>{h}</h2><p>{p}</p></section>' for h,p in blocks)+'</div>'
def info(k,title,desc,blocks,photo='',actions='',faq=False,cta=True):
 page(k,title,desc,intro(title,title,desc,photo,actions)+copyblock(blocks)+(faqs() if faq else ''),cta)
info('about','About Reliable','We’re a small team of plumbers, electricians and builders serving homes and businesses in Edgware and the surrounding area.',[
 ('One team for the whole job','A leaking shower can mean more than a new seal. There may be a pipe to repair, tiles to replace and a ceiling to put right. We bring those trades together so you can explain the problem once.'),
 ('Local experience','Between us, we have nearly two decades of experience in and around Edgware. Reliable Plumbing & Electric Ltd was incorporated in 2025. You can '+link(register,'check our company record at Companies House')+'.'),
 ('Before your visit','Tell us about the problem and where you are. We’ll discuss what needs to be inspected, whether other trades are likely to be involved and what the visit will cost. Ask us about any qualifications, insurance or certification relevant to your job.'),
 ('After your visit','Keep your quote, invoice and any certificates together. If something needs attention, use our '+link('/support/','aftercare and complaints page')+' to get in touch.')],'edgware',buttons())
page('areas','Areas we cover','Check your location for plumbing and electrical services around Edgware.', area().replace('<h2>Serving Edgware<br>and nearby areas.</h2>',h1('Edgware &amp; nearby areas')).replace('class="local"','class="local areapage"')+copyblock([('Your local team','Our base is Edgware, HA8. Travel time and availability depend on the trade, the size of the job and our other visits that day.'),('Further afield?', 'Call '+call(tel,'inlinecall')+' with the first half of your postcode and a short description. We’ll check whether we can attend and discuss any travel costs before booking.')])+f'<section class="wrap block services"><h2>Explore our services</h2>{cards()}</section>')
info('pricing','Pricing & quotes','A tap repair and a bathroom refit need different estimates. Speak to us about the work, materials and access for a price specific to your property.',[
 ('Repairs & diagnostic visits','Tell us what has happened and when it started. Where an inspection is needed, check the call-out fee, minimum charge and labour rate before booking. Ask what you will pay if the fault cannot be fixed on the first visit.'),
 ('Planned installations','A model number, a photo or a simple room plan helps us understand what you have in mind. Make clear which fittings you are supplying and whether you need the existing fittings removed.'),
 ('What to check on a quote','Ask for a written total including labour, materials, travel, waste disposal and any applicable VAT. Check whether the price is fixed or estimated and how long it’s valid. Agree any changes to the scope and extra cost before additional work starts.'),
 ('Before you agree','Confirm timing, payment arrangements and any warranty or cancellation terms. '+link('/terms/','Read about your cancellation rights')+'.')],'plumbing',buttons(),True)
info('business','Landlords & businesses','Arrange a repair at a rented home, plan work between tenancies or discuss improvements to your business premises.',[
 ('Repairs at occupied properties','Tell us who can authorise costs, when access is possible and whether the problem affects other units. Please leave tenant details and entry codes out of the first message.'),
 ('Between tenancies','Combine jobs such as replacing worn taps, renewing bathroom seals and changing damaged switches. Send a room-by-room list and the date the property needs to be ready.'),
 ('Commercial premises','For work at shops or offices, include any limits on noise, parking or access. Mention if water or power interruptions would affect customers or other businesses.'),
 ('Quotes and paperwork','Confirm billing details, purchase order requirements and any site-specific documentation before agreeing the visit. Ask which certificates apply to your specific works.')],'electrical',buttons('multiple'))

contact=f'{link("mailto:"+email,email)} or call {call(tel,"inlinecall")}'
page('contact','Contact us','Talk to Reliable Plumbing & Electric Ltd by phone or email.', intro('Contact us','Contact us','Call for urgent repairs or send us the details of a planned job.')+f'''<section class="wrap block contacttiles"><div class="tiles">
<article>{i('phone')}<h2>Call the team</h2><p>For availability, existing bookings and urgent repairs.</p>{call(tel,'textlink')}</article>
<article>{i('mail')}<h2>Email us</h2><p>Send photos, plans or a question about your project.</p>{link('mailto:'+email,email,'textlink')}</article>
<article>{i('doc')}<h2>Plan a job</h2><p>Send a quote request online.</p>{quote()}</article></div></section>'''+copyblock([('Already had a visit?',link('/support/','Get aftercare or raise a concern')+'. Have your invoice or job reference handy if you have one.'),('Postal address',esc(company)+'<br>'+address+'<br>For correspondence. Please arrange visits by phone.')]),False)
page('emergency','Emergency help','Who to call for urgent plumbing or electrical problems, a gas leak or a power cut.',intro('Emergency help','Emergency help','If there’s a fire or anyone is in immediate danger, get to safety and call 999.',cta=link('tel:999',i('phone')+'Call 999','btn'))+f'''<section class="wrap block emergencies"><div class="tiles">
<article><h2>Smell gas?</h2><p>Leave the building. Avoid flames and electrical switches. From outside, call the National Gas Emergency Service immediately.</p>{link('tel:0800111999',i('phone')+'0800 111 999','btn')}</article>
<article><h2>Power cut?</h2><p>If the electricity supply to your area has failed, contact the local electricity network operator. Stay well away from damaged cables.</p>{link('tel:105',i('phone')+'Call 105','btn')}</article>
<article><h2>Urgent repair?</h2><p>For leaks, blocked drains or an electrical fault with no immediate danger, call Reliable to check availability and charges.</p>{call()}</article></div></section>'''+copyblock([('Water near electrics','Keep clear of wet electrical equipment and affected areas. Do not touch electrical switches or appliances. If there’s immediate danger, call 999 from a safe place.'),('Gas work','Only a Gas Safe registered engineer qualified for the work should carry out domestic gas work. '+link('https://www.gassaferegister.co.uk/','Check the Gas Safe Register')+'. Do not use the quote form to report a gas emergency.'),('When you call for a repair','Give your postcode, the location of the fault and whether it is getting worse. Attendance is subject to availability. We cannot guarantee an arrival time or round-the-clock cover.')]),False)
info('support','Aftercare & complaints','Tell us what happened and what you would like us to put right. For an urgent safety issue, use the emergency help page first.',[
 ('How to get in touch','Email '+contact+'. You can also write to '+esc(company)+', '+address+'. Please include a job reference or the date of the visit, what went wrong and the best way to reach you.'),
 ('What happens next','We’ll check the job details, ask for further information or arrange an inspection where appropriate, and explain our proposed resolution. If you disagree, ask for a review and a written response.'),
 ('Your options','Your statutory rights continue to apply. You can obtain independent help from '+link('https://www.citizensadvice.org.uk/consumer/','Citizens Advice')+'. For a concern about personal information, see '+link('/privacy/','privacy and cookies')+'.')],actions=link('/emergency/','Emergency help','btn'),cta=False)
info('terms','Terms & cancellations','These terms explain how website enquiries work and what to check before agreeing to a job.',[
 ('Who we are',esc(company)+' is registered in England and Wales under number '+link(register,'16419256')+'. Our registered office is '+registered+'. Email '+contact+'.'),
 ('Using this site','The information here is general guidance. A professional needs to assess your specific installation. Images are AI-generated illustrations of typical work, staff and vehicles. They do not document real jobs or identify a particular engineer.'),
 ('Enquiries and appointments','You can review your details before submitting the online request. Sending an enquiry does not book a visit, accept a quote or authorise a charge. No payment is taken on this site. Contact us by phone if you have not heard back.'),
 ('Agreeing work','Before you commit, confirm the scope, timescale, total price including taxes or how it is calculated, any attendance or diagnostic fees, materials, payment, cancellation and aftercare arrangements. Ask for these details in writing. The terms agreed for your job apply alongside your legal rights.'),
 ('Cancelling a service','For many consumer service contracts agreed at a distance or away from our premises, the cancellation period ends 14 days after the day you enter into the contract. Exceptions apply. Contact us promptly by phone, post or email with a clear statement that you wish to cancel. Keep a copy. You can use the wording below or your own.'),
 ('Starting early and urgent work','If you expressly request an early start within the cancellation period and the required information has been provided, you may have to pay a proportionate amount for work completed before cancellation. The right can end on full performance with your prior express request and acknowledgement. A visit specifically requested for urgent repairs or maintenance is generally exempt for that urgent work and necessary replacement parts. Extra work or goods may still carry cancellation rights.'),
 ('Example cancellation notice',f'To {esc(company)}, {address}, {email}.<br><br>I give notice that I cancel my contract for the following service [describe service], ordered on [date].<br>Name [your name]<br>Address [your address]<br>Date [today’s date]<br>Signature [only if sent on paper]'),
 ('Consumer rights','Services must be carried out with reasonable care and skill. Depending on the circumstances, remedies can include repeat performance or a price reduction. Nothing here limits your statutory rights. See '+link('/support/','aftercare and complaints')+' for help.')],cta=False)
info('privacy','Privacy & cookies','How information is handled when you browse this site or ask us about a job. Updated 31 December 2026.',[
 ('Who handles your information',esc(company)+', '+address+', is the controller for customer enquiries. Email '+contact+' about your information or to make a complaint.'),
 ('Browsing and cookies','The site uses local images and fonts. It sets no advertising or analytics cookies and uses no tracking pixels. Cloudflare hosts this website. It may use essential session and security cookies and process technical information such as IP addresses, device details, requested pages and timestamps to deliver and protect the site. See '+link('https://www.cloudflare.com/privacypolicy/','Cloudflare’s privacy notice')+'.'),
 ('Online quote requests','Searches, postcode checks and draft requests stay in your browser until you submit a quote. When you select Send request, we store your name, email, phone number, postcode, service and job details in Supabase so our team can review your request and contact you. We use a daily hash of your IP address to limit spam.'),
 ('Email notifications','After we save your request, your browser sends the same details and a reference directly to Web3Forms to notify our team by email. Web3Forms receives your IP address as part of that connection. We do not include it in the message fields. Web3Forms may store your submission and technical information such as your IP address and browser details. It may share your IP address and email address with spam prevention services. See '+link('https://web3forms.com/privacy','the Web3Forms privacy notice')+'. If the email fails, we still have your saved request.'),
 ('Your confirmation','When automatic confirmations are enabled, we send your email address, request details and reference to Brevo to email you a copy. We do not send your IP address to Brevo. Check your email address before submitting.'),
 ('When you contact us','We receive the details you choose to share, such as your name, contact information, postcode, job description and any photos. We use them to respond, prepare estimates, arrange visits and carry out agreed work. We may need more details to prepare a quote. Please leave out payment details, access codes and sensitive personal information.'),
 ('Legal bases','We rely on steps you ask us to take before entering a contract and performance of the contract for your own quote or job. Our legitimate interests include answering general and business enquiries, keeping the site secure and resolving disputes. Legal obligations may require us to keep tax records. Enquiries do not sign you up for marketing.'),
 ('Who receives data','Relevant staff, technical and communication service providers, tradespeople involved in a job and professional advisers may need access. We may share information when required by law. Providers may process information outside the UK. Where required, transfers need a UK adequacy decision or appropriate safeguards such as approved contractual terms. Contact us for details and copies of applicable safeguards.'),
 ('Retention','We keep enquiry information while dealing with your request and any related follow-up. For accepted work, the length of retention depends on accounting obligations, applicable guarantees and the time needed to resolve legal claims. Information should be deleted or anonymised once those purposes end.'),
 ('Your rights','Depending on the circumstances you can request access, correction, deletion, restriction or portability of your information and object to processing based on legitimate interests. You can withdraw consent where it is used. We make no solely automated decisions with legal or similarly significant effects through this site.'),
 ('Complaints','Email '+link('mailto:'+email+'?subject=Data%20protection%20complaint',email)+' or write to our postal address at '+address+' describing your concern. We will acknowledge a data protection complaint within 30 days, investigate and respond without undue delay. You may complain to the '+link('https://ico.org.uk/make-a-complaint/','Information Commissioner’s Office')+'.')],cta=False)
info('accessibility','Accessibility','If you find a barrier on this website, you can request help by phone or email.',[
 ('Using the website','Use Tab and Shift+Tab to move through links and controls. Press Enter to follow a link, Space to expand a menu and Escape to close it. A skip link takes you straight to the page content. You can also use your browser’s zoom and text size settings.'),
 ('Getting help','Email '+contact+' for an alternative to the online form. If a page is difficult to use, let us know which page, what happened and what format works for you.')],cta=False)
page('quote','Request a quote','Request a quote online for plumbing, electrical and property work.',f'''<section class="request"><div class="wrap reqgrid"><div>{ey('Get in touch')}{h1("Request a quote")}<p>Tell us what needs doing. Review your details before sending your request directly to our team.</p>
<h3>Need help sooner?</h3><p>Call for current availability.</p>{call(tel,'headcall')}<p>{link('/emergency/','Emergency contacts','textlink')}</p></div>
<div class="paper" id="request">
<noscript>To request a quote, email {contact}. Include your postcode and the service you need.</noscript>
<form id="quote" hidden><div class="formrow"><label>Service<span class="select"><select required id="service">{selection()}</select>{i("chevron")}</span></label>
<label>Postcode<input required id="post" autocomplete="postal-code" placeholder="e.g. HA8 6LE" maxlength="10"></label></div>
<label>What needs doing?<textarea id="task" placeholder="Describe the problem or the work you’re planning" rows="4" maxlength="430" required></textarea></label>
<label>Your name<input id="client" autocomplete="name" required maxlength="60"></label>
<label>Email address<input required id="email" type="email" maxlength="254" autocomplete="email"></label>
<label>Phone number<input required id="number" type="tel" maxlength="22" autocomplete="tel"></label>
<input hidden id="website" name="website" autocomplete="off" tabindex="-1">
<p class="note">Leave out access codes and payment details. We save your request in Supabase. Check your email address so any confirmation reaches you. Your browser sends your request to Web3Forms to email our team. Web3Forms can see your IP address. {link('/privacy/','Privacy notice')}</p>
<button class="btn" type="submit">Review request</button></form>
<div id="review" hidden><h2 tabindex="-1">Review your request</h2><p id="draft"></p>
<p>Sending this request won’t book a visit or incur a charge.</p>
<div class="buttons"><button id="sendquote" class="btn">Send request</button><button id="edit" class="textlink">Edit details</button></div>
<p role="status" id="feedback"></p>
<p id="fallback" hidden>Need help? Email {link("mailto:"+email,email)} or call {call(tel,"inlinecall")}.</p></div>
<div hidden id="sent"><h2 tabindex="-1">Request received</h2><p>Thank you. We’ll use your contact details to follow up about the work.</p><p id="reference"></p><p id="mailnote" role="status" hidden>Your request is saved, but we couldn’t confirm the email alert. For urgent work, please call {call(tel,"inlinecall")}.</p>{link('/','Back to home','textlink')}</div></div></div></section>''',False)
idx=[['/'+key+'/',val[0],val[1]] for key,val in pages.items() if key]
for key,(name,title,desc,jobs,questions) in trades.items():
 idx+=[[f'/{key}/#{slug(n)}',n,d] for n,d,q in jobs]
(out/'data.js').write_text('const siteIndex='+json.dumps(idx)+';\nconst jobNames='+json.dumps({key:[n for n,d,q in v[3]] for key,v in trades.items()})+';',encoding='utf-8')
for doc in out.rglob('index.html'):
 data=doc.read_text(encoding='utf-8').replace('<script defer src="/app.js">','<script defer src="/data.js"></script><script defer src="/app.js">')
 if doc.parent.name=='quote': data=data.replace("default-src 'self';", "default-src 'self'; connect-src 'self' https://api.web3forms.com/submit;").replace('/app.js"','/app.js?v=6"')
 doc.write_text(data,encoding='utf-8')
error_page = f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Page not found | {esc(company)}</title>
<link rel="stylesheet" href="/style.css"><link rel="icon" href="/assets/mark.svg"></head>
<body><header><div class="wrap head">{logo}</div></header><main class="intro"><div class="wrap">
{ey("Error 404")}{h1("We couldn’t find that page")}<p>Use our service menu on the homepage or contact the team for help.</p>
{link('/','Back to home','btn')} {link('/contact/','Contact us','btn outline')}</div></main></body></html>'''
(out/'404.html').write_text(error_page, encoding='utf-8')
print(len(pages),'pages built, plus a 404 page')

