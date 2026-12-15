// AOL Mail cleanup helpers (paste into the AOL Mail tab via javascript_tool).
// Rows: main [role=row]; sender email in a [title*="@"] attribute; toolbar buttons in <header> (aria-label Delete).
// Run long jobs in the background (runQ(...) then poll QOUT) - a foreground call times out after 45s.
window.sleep=ms=>new Promise(r=>setTimeout(r,ms));
window.STRIP=/[\p{Cf}\p{Cn}\p{Co}\u{E0000}-\u{E0FFF}︀-️\u{E0100}-\u{E01EF}ᅟᅠㅤﾠ⠀͏᠎￹-￻]/gu;
window.KEEP0=/insur|coverage|medicare|medicaid|loan|lend|credit|card|bank|debt|mortgage|refinanc|\bADT\b|vivint|simplisafe|brinks|security|secure (option|login|your account|message)|warrant|GLP|ozempic|semaglutide|tirzepatide|medical|dental|vision|\bIRS\b|\btax|lawsuit|settlement|social security|retire|\bCOLA\b|account|password|verif|\border|shipped|shipping|deliver|receipt|invoice|payment|reservation|booking|itinerar|confirm|ticket|enroll|course|chargeback|\bRe:|\bFwd?:|claim|eligib|\bjob|approv|membership|benefit|prescri|pharmac|AARP|obamacare|home shield|funeral|burial|annuit|veteran|save one person|donat|rabbi|chabad|torah|synagog|church|dating|singles|refund|subscription|renew|doctor|clinic|hospital|cancer|diabet|lauren|campaign|kidney|donor|moosend|blip|amazing journeys|jewish/i;
// also test a homoglyph-normalised copy (0->o, 1/í->i) so "lnsurance", "Iíberty MutuaI", "Cred1t" are kept
window.KEEP={test:t=>{const n=t.replace(/0/g,'o').replace(/[íìï1|]/g,'i');return KEEP0.test(t)||KEEP0.test(n)||/[il1|í]nsur|mutua[il1]|cred[il1]t|[l1i]oan|cloud|storage|required|action needed|suspend|expir|quote|wealth|invest|stock|share|crypto|gold|silver/i.test(n);}};
window.rowsInfo=()=>[...document.querySelectorAll('main [role=row]')].map(r=>{const t=[...r.querySelectorAll('[title*="@"]')].map(e=>e.getAttribute('title'));const em=(t[0]||'');return {r,dom:em.split('@').pop().toLowerCase(),from:em.toLowerCase(),txt:r.innerText.replace(window.STRIP,'').replace(/\s+/g,' '),cb:r.querySelector('input[type=checkbox]')}});
window.doSearch=async q=>{const i=document.querySelector('input[aria-label=Search]');const set=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;i.focus();set.call(i,q);i.dispatchEvent(new Event('input',{bubbles:true}));await sleep(300);i.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',keyCode:13,bubbles:true}));await sleep(3800);};
window.scroller=()=>{let sc=document.querySelector('main [role=grid]');while(sc&&sc.scrollHeight<=sc.clientHeight+5)sc=sc.parentElement;return sc;};
// Strict keep filter for known bulk marketers (Dec 6 night): keeps only real-account/personal rows.
window.KS=/\bRe:|\bFwd?:|receipt|invoice|order (#|confirm|number|no\.)|your order|payment (received|confirm)|refund|security code|passcode|password|statement is|save one person|donat/i;
// Never select Lauren's own mail (search shows her sent rows as "me" / save1person@aol.com).
window.ME=x=>x.from=='save1person@aol.com'||/^me\b/i.test(x.txt);
// Scope searches to the Inbox: https://mail.aol.com/f/search?keyword=from%3A<domain>&folders=1 (folders=4 = Recently Deleted). Plain search spans ALL folders incl. Sent.
window.LOG=window.LOG||{};window.KEPT=window.KEPT||{};
window.delDom=async(domain,domRe,keep)=>{keep=keep||KS;domRe=domRe||new RegExp('(^|\\.)'+domain.replace(/\./g,'\\.')+'$');await doSearch('from:'+domain);let total=0;const keptSet=new Set();
 for(let round=0;round<80;round++){const sc=scroller();if(sc)sc.scrollTop=0;await sleep(600);let ticked=0;const seenK=new Set();
  for(let s=0;s<25;s++){for(const x of rowsInfo()){const k=x.from+'|'+x.txt.slice(0,80);if(seenK.has(k))continue;seenK.add(k);if(ME(x))continue;if(!domRe.test(x.dom))continue;if(keep.test(x.txt)){keptSet.add(x.txt.slice(0,70));continue;}if(x.cb&&!x.cb.checked){x.cb.click();ticked++;await sleep(40);}}if(ticked>=40)break;const sc2=scroller();if(!sc2)break;const b=sc2.scrollTop;sc2.scrollTop+=sc2.clientHeight*0.9;await sleep(700);if(sc2.scrollTop==b)break;}
  if(!ticked)break;for(const x of rowsInfo()){if(x.cb&&x.cb.checked&&(ME(x)||!domRe.test(x.dom)||keep.test(x.txt))){x.cb.click();}}[...document.querySelectorAll('header button')].find(b=>b.getAttribute('aria-label')=='Delete').click();total+=ticked;await sleep(2500);}
 LOG[domain]=(LOG[domain]||0)+total;KEPT[domain]=keptSet.size;return domain+': deleted '+total+', kept '+keptSet.size;};
window.runQ=async list=>{window.QOUT=window.QOUT||[];for(const d of list){try{QOUT.push(await delDom(d));}catch(e){QOUT.push(d+' ERR '+e);}}QOUT.push('DONE');};
// scan(query,max): scroll a result list and aggregate "count/keepHits domain :: samples" into a string
window.scan=async(q,max=600)=>{if(q)await doSearch(q);const seen=new Map();let stall=0;while(seen.size<max&&stall<4){const sc=scroller();const before=seen.size;for(const x of rowsInfo()){const k=x.from+'|'+x.txt.slice(0,60);if(!seen.has(k))seen.set(k,x);}if(!sc)break;if(seen.size==before)stall++;else stall=0;sc.scrollTop+=sc.clientHeight*0.9;await sleep(900);}const agg={};for(const x of seen.values()){const a=agg[x.dom]||(agg[x.dom]={n:0,keep:0,s:''});a.n++;if(KEEP.test(x.txt))a.keep++;if(a.s.length<70)a.s+=x.txt.slice(0,60)+' ¦ ';}return Object.entries(agg).sort((a,b)=>b[1].n-a[1].n).map(([d,a])=>a.n+'/'+a.keep+' '+d+' :: '+a.s).join('\n');};
// Dec 7-8 night: Inbox-scoped SPA search (no reload, helpers stay loaded). Wait for rows from the searched domain.
window.doSearch=async(q,folder)=>{history.pushState({},'','/f/search?keyword='+encodeURIComponent(q)+'&folders='+(folder||1));dispatchEvent(new PopStateEvent('popstate',{state:{}}));const d=q.replace(/^from:/,'').toLowerCase();for(let i=0;i<20;i++){await sleep(500);const r=rowsInfo();if(r.length&&r.some(x=>x.dom.endsWith(d)))return r.length;}await sleep(1000);return rowsInfo().length;};
// In delDom use up to 25 scroll steps per round (not 4) so domains whose newest rows are all kept are not reported as 0, and untick any checked row that is not from the domain or is Lauren's own before pressing Delete. Default keep filter: KS.
// Dec 8 00:13 run: patches above applied in-file (25 scroll steps, untick guard, default KS). runQ accepts [domain, keepRegex] pairs.
window.runQ=async list=>{window.QOUT=window.QOUT||[];for(const d of list){const [dd,k]=Array.isArray(d)?d:[d];try{QOUT.push(await delDom(dd,null,k));}catch(e){QOUT.push(dd+' ERR '+e);}}QOUT.push('DONE');};
// Delete one sender ADDRESS only (e.g. store-news@amazon.com) while keeping the brand's order/shipping addresses:
window.ME0=window.ME0||window.ME;window.ADDR=null;window.ME=x=>ME0(x)||(ADDR&&x.from!==ADDR);
window.delAddr=async(addr,keep)=>{ADDR=addr;try{return await delDom(addr,/./,keep||KS);}finally{ADDR=null;}};
// Dec 8 01:14 run: delete by sender DISPLAY NAME across rotating spoof domains (row text starts with the sender name).
// Usage: runQ([{match:'"Go Viral Story"',re:/^\W?Go\s?Viral\s?Story/i}, 'domain.com', ...]). NEVER domain-delete oknotify2.com (OkCupid) or talklinecommunications.com (Jewish charities).
window.delMatch=async(q,rowRe,keep)=>{keep=keep||KS;history.pushState({},'','/f/search?keyword='+encodeURIComponent(q)+'&folders=1');dispatchEvent(new PopStateEvent('popstate',{state:{}}));await sleep(5000);let total=0;
 for(let round=0;round<200;round++){const sc=scroller();if(sc)sc.scrollTop=0;await sleep(600);let ticked=0;const seenK=new Set();
  for(let s=0;s<25;s++){for(const x of rowsInfo()){const k=x.from+'|'+x.txt.slice(0,80);if(seenK.has(k))continue;seenK.add(k);if(ME(x)||!rowRe.test(x.txt)||keep.test(x.txt))continue;if(x.cb&&!x.cb.checked){x.cb.click();ticked++;await sleep(40);}}if(ticked>=40)break;const sc2=scroller();if(!sc2)break;const b=sc2.scrollTop;sc2.scrollTop+=sc2.clientHeight*0.9;await sleep(700);if(sc2.scrollTop==b)break;}
  if(!ticked)break;for(const x of rowsInfo()){if(x.cb&&x.cb.checked&&(ME(x)||!rowRe.test(x.txt)||keep.test(x.txt)))x.cb.click();}[...document.querySelectorAll('header button')].find(b=>b.getAttribute('aria-label')=='Delete').click();total+=ticked;await sleep(2500);}
 LOG['match:'+q]=(LOG['match:'+q]||0)+total;return 'match '+q+': deleted '+total;};
window.runQ=async list=>{window.QOUT=window.QOUT||[];for(const d of list){if(d&&typeof d==='object'&&d.re){try{QOUT.push(await delMatch(d.match,d.re));}catch(e){QOUT.push(d.match+' ERR '+e);}continue;}const [dd,k]=Array.isArray(d)?d:[d];try{QOUT.push(await delDom(dd,null,k));}catch(e){QOUT.push(dd+' ERR '+e);}}QOUT.push('DONE');};
// Never start a second runQ while one is running (two chained starts ran concurrently on Dec 8).
// Dec 8 03:13 run: guard real insurer/government domains in every sweep, and use 8 scroll steps per delMatch round (25 was 3x slower, same results).
window.REALDOM=/(^|\.)(libertymutual|geico|progressive|statefarm|allstate|healthcare\.gov|medicare\.gov|ssa\.gov|irs\.gov|aarp|uhc|humana|aetna|cigna|bcbs|floridablue|travelers|nationwide|usaa|farmers|chubb|metlife|prudential|globelife|mutualofomaha|lemonade|selectquote|fidelitylife|alltrustfl|inmomentfeedback|ahs|oknotify2|talklinecommunications)\b/;window.ME1=window.ME1||window.ME;window.ME=x=>ME1(x)||REALDOM.test(x.dom);
window.delMatch=new Function('return '+delMatch.toString().replace('s<25;','s<8;').replace('await sleep(5000)','await sleep(3500)'))();
// Dec 13 01:13 run: also guard these real senders: mygreencondo helpareporter dealerserviceplans savingsonquotes nc1polanse easyinnkeeping (Ann Wigmore retreat bookings). Deep-scan trick: repeatedly set scroller().scrollTop=scrollHeight (1.5s apart, ~260x = back to summer 2026) then scan - old Inbox mail is full of spoof domains.
// Dec 13 03:13 run: fastest way to reach old mail = Inbox-scoped date search /f/search?keyword=before%3A2025%2F06%2F01&folders=1 (~200 rows each; step the date back). Deep-jump got too slow (~5 s/load).
// ===== Dec 14-15 23:13 run: FASTEST METHOD SO FAR (~4,800 in 45 min). Paste this block alone into a fresh AOL tab (self-contained). =====
// Finding old bulk senders: keyword search OLDEST FIRST reaches 2010-2024 mail ("before:" searches return nothing before late 2024):
//   scanKW(['free shipping|dateAsc','webinar|dateAsc','deals|dateAsc']) then put(); read with read_console_messages pattern AOLSCAN.
//   Folder sorts also work: /f/folders/1?order=dateAsc or ?order=senderAsc. javascript_tool output is cut at ~1,000 chars and blocked if it contains "=" or links,
//   so list senders/subjects only; change the AOLSCAN tag each time (console "clear" does not clear old lines).
// Keep each browser_batch under ~120 s of waits. Closing the group's first tab can drop the whole tab group - close tabs only at the end.
window.sleep=ms=>new Promise(r=>setTimeout(r,ms));
window.rowsInfo=()=>[...document.querySelectorAll('main [role=row]')].map(r=>{const t=[...r.querySelectorAll('[title*="@"]')].map(e=>e.getAttribute('title'));const em=(t[0]||'').toLowerCase();return {r,dom:em.split('@').pop().replace(/[>\s].*$/,''),from:em,txt:r.innerText.replace(/[\p{Cf}\p{Cn}\p{Co}]/gu,'').replace(/\s+/g,' ').trim(),cb:r.querySelector('input[type=checkbox]')}}).filter(x=>x.from);
window.scroller=()=>{let sc=document.querySelector('main [role=grid]');while(sc&&sc.scrollHeight<=sc.clientHeight+5)sc=sc.parentElement;return sc;};
window.KB=/\bRe:|\bFwd?:|receipt|invoice|order|payment|refund|security code|passcode|password|statement|save one person|donat|finkelstein|booking|itinerar|reservation|confirm|check.?in|shipped|delivered|delivery (update|today)|tracking|ticket|renew|charge|cancel|your trip|account|verif/i;
window.REALDOM=/(^|\.)(libertymutual|geico|progressive|statefarm|allstate|aarp|uhc|humana|aetna|cigna|bcbs|floridablue|travelers|nationwide|usaa|farmers|chubb|metlife|prudential|globelife|mutualofomaha|lemonade|selectquote|fidelitylife|alltrustfl|inmomentfeedback|ahs|oknotify2|talklinecommunications|mygreencondo|helpareporter|dealerserviceplans|savingsonquotes|nc1polanse|easyinnkeeping)\.|\.gov$/;
window.ME=x=>x.from.includes('save1person@aol.com')||/^me\b/i.test(x.txt)||REALDOM.test(x.dom);
window.nav=u=>{history.pushState({},'',u);dispatchEvent(new PopStateEvent('popstate',{state:{}}));};
window.SPOOF=new Set();window.BRAND=new Set();window.DEL={};window.COUNTS={};window.ERRS=0;window.QDONE=1;window.STOP=0;
window.hit=(S,d)=>{if(S.has(d))return 1;const p=d.split('.');for(let i=1;i<p.length-1;i++)if(S.has(p.slice(i).join('.')))return 1;return 0;};
// spoof domains: delete all; real brands: delete unless KB (order/receipt/account words)
window.judge=x=>ME(x)?0:hit(SPOOF,x.dom)?(/save one person/i.test(x.txt)?0:1):hit(BRAND,x.dom)?(KB.test(x.txt)?0:1):0;
window.delBtn=()=>[...document.querySelectorAll('header button')].find(b=>b.getAttribute('aria-label')=='Delete');
window.noMatch=()=>/No matching messages/.test(document.querySelector('main')?.innerText.slice(0,400)||'');
// sweep the current list: tick judged rows while scrolling, delete every 60
window.sweep=async(tmax=300)=>{const t0=Date.now();let total=0;let sc=scroller();if(sc)sc.scrollTop=0;await sleep(300);let pend=[],stall=0,last='';
 const flush=async()=>{if(!pend.length)return;for(const x of rowsInfo())if(x.cb&&x.cb.checked&&!judge(x))x.cb.click();await sleep(150);const b=delBtn();if(!b||b.disabled){ERRS++;pend=[];return;}b.click();for(const d of pend)DEL[d]=(DEL[d]||0)+1;total+=pend.length;pend=[];await sleep(2300);};
 while(stall<3&&Date.now()-t0<tmax*1000){const rs=rowsInfo();for(const x of rs)if(judge(x)&&x.cb&&!x.cb.checked){x.cb.click();pend.push(x.dom);await sleep(20);}
  if(pend.length>=60){await flush();stall=0;last='';continue;}sc=scroller();if(!sc)break;const sig=rs.map(x=>x.txt.slice(0,30)).join();stall=sig==last?stall+1:0;last=sig;sc.scrollTop+=sc.clientHeight*0.85;await sleep(450);}
 await flush();return total;};
window.sweepD=async d=>{nav('/f/search?keyword='+encodeURIComponent('from:'+d)+'&folders=1');await sleep(900);let ok=0;for(let i=0;i<24;i++){await sleep(300);if(rowsInfo().some(x=>x.dom.endsWith(d))){ok=1;break;}if(i>3&&noMatch())break;}if(!ok)return 0;await sleep(500);return sweep();};
// runQ(list,'b') brands / runQ(list,'s') spoofs; repeats each domain until empty; poll QDONE / COUNTS; STOP=1 to stop
window.runQ=async(list,kind)=>{if(!QDONE)return 'busy';QDONE=0;for(const d of list)(kind=='b'?BRAND:SPOOF).add(d);for(const d of list){if(STOP)break;window.QI=d;let tot=0;for(let k=0;k<15&&!STOP;k++){let n=0;try{n=await sweepD(d);}catch(e){ERRS++;}tot+=n;if(n<15)break;}COUNTS[d]=tot;}QDONE=1;};
window.ALL={};window.SHOWN=new Set();
window.scanKW=async(list,cap=500,tmax=25)=>{window.KDONE=0;for(const q of list){const [kw,ord]=q.split('|');nav('/f/search?keyword='+encodeURIComponent(kw)+'&folders=1'+(ord?'&order='+ord:''));await sleep(1500);for(let i=0;i<14&&!rowsInfo().length;i++)await sleep(400);await sleep(700);const seen=new Set();let stall=0;const t0=Date.now();while(stall<12&&seen.size<cap&&Date.now()-t0<tmax*1000&&!STOP){const b=seen.size;for(const x of rowsInfo()){const k=x.from+'|'+x.txt.slice(0,90);if(seen.has(k))continue;seen.add(k);const a=ALL[x.dom]||(ALL[x.dom]={n:0,s:[]});a.n++;if(a.s.length<2&&!/=|http/.test(x.txt.slice(0,62)))a.s.push(x.txt.slice(0,62));}const sc=scroller();if(!sc)break;stall=seen.size==b?stall+1:0;sc.scrollTop+=sc.clientHeight*0.9;await sleep(400);}}KDONE=1;};
window.put=(tag='AOLSCAN',min=2)=>{const L=Object.entries(ALL).filter(([d,a])=>a.n>=min&&!SHOWN.has(d)).sort((a,b)=>b[1].n-a[1].n).map(([d,a])=>{SHOWN.add(d);return a.n+' '+d+' | '+(a.s[0]||'').slice(0,40)});for(let i=0;i<L.length;i+=14)console.log(tag+' '+L.slice(i,i+14).join(' ## '));return L.length};
// ===== Dec 15 00:13 run additions (paste after the block above) =====
// JUMP TO ANY DATE: keyword "free after:2023/06/01" with &order=dateAsc lists Inbox mail starting at that date. A bare "after:DATE" only works up to ~2019; add a word (free, sale, save, off) for later years.
// Plain folder scan /f/folders/1?order=dateAsc reads ~36 rows/s. Page slows to a crawl if you idle outside the browser (bash sleep): wait with browser_batch "wait" steps instead.
window.fastScan=async(qs,t,tag,min)=>{KDONE=0;for(const q of qs){nav('/f/search?keyword='+encodeURIComponent(q)+'&folders=1&order=dateAsc');await sleep(2500);for(let i=0;i<10&&!rowsInfo().length;i++)await sleep(300);const seen=new Set();let st=0;const t0=Date.now();while(st<10&&Date.now()-t0<t*1000){const b=seen.size;for(const x of rowsInfo()){const k=x.from+'|'+x.txt.slice(0,90);if(seen.has(k))continue;seen.add(k);const a=ALL[x.dom]||(ALL[x.dom]={n:0,s:[]});a.n++;if(a.s.length<2&&!/=|http/.test(x.txt.slice(0,62)))a.s.push(x.txt.slice(0,62));}const sc=scroller();if(!sc)break;st=seen.size==b?st+1:0;sc.scrollTop+=sc.clientHeight*0.95;await sleep(250);}}KDONE=1;put(tag,min)};
// e.g. ALL={};fastScan(['sale after:2019/01/01','sale after:2020/01/01'],10,'AOLX',6)  (8 dates x 10 s = ~110 s), then read console pattern AOLX.
// Queue worker: BQ.push('a.com','b.com');worker();  (add a domain to SPOOF first to delete everything from it, otherwise order/account words are kept)
window.BQ=[];window.W=0;window.worker=async()=>{if(W)return;W=1;while(!STOP){if(!QDONE||!BQ.length){await sleep(1000);continue}const d=BQ.shift();await runQ([d],'b');}W=0};
window.st=()=>[W,BQ.length,QI,ERRS,Object.values(COUNTS).reduce((a,b)=>a+b,0),Object.entries(COUNTS).filter(e=>e[1]).slice(-14).map(e=>e.join(' ')).join(', ')].join(' ; ');
// ===== Dec 15 01:13 run additions (paste last) =====
// Wider keep filter: travel + freelancer-account mail was wrongly swept (Spirit, Hotels.com, JetBlue, Fiverr - all restored; never domain-delete those).
window.KB2=/boarding|upcoming (flight|stay|trip)|your (flight|stay|ride)|flight \d+|travel tips|take-?off|new messages? from|your brief|appointment|reminder: your|policy|bill\b|due\b/i;
window.KB={test:((a,b)=>t=>a.test(t)||b.test(t))(window.KB,window.KB2)};
window.REALDOM={test:((a,b)=>d=>a.test(d)||b.test(d))(window.REALDOM,/(^|\.)(themoms|spiritgrow|mgproperties|nonprofitmegaphone|secureserver|spirit-airlines|spirit|jetblue|hotels|fiverr|gmail|yahoo|aol|hotmail|outlook|icloud|me|msn|comcast|verizon|att|bellsouth)\.|\.edu$/)};
// ~20% faster sweep: delete 95 at a time
window.sweep=new Function('return '+sweep.toString().replace('pend.length>=60','pend.length>=95').replace('sleep(450)','sleep(320)'))();
// Chain a scan after the delete queue: BQ.push(...);worker();kAfter(['tips after:2021/01/01'],9,'AOLZ',4); Keep browser_batch under ~95 s of waits (longer ones lose the connection).
window.kAfter=(qs,t,tag,min)=>{(async()=>{while(BQ.length||!QDONE)await sleep(500);await sleep(500);ALL={};await fastScan(qs,t,tag,min)})()};
// Restore a sender: /f/search?keyword=from%3A<domain>&folders=4 -> tick the select-all box -> "Select all N" -> Move -> New mail.
// ===== Dec 15 02:13 run additions (paste last) =====
// 1) FIND HIDDEN SPOOFS BY BRAND NAME: search from:"<brand>" and list rows whose display name is the brand but whose domain is not. Each domain found usually holds 1-60 other spoof emails, so add all of them to SPOOF and queue the whole domain.
//    await dry([['photo stick','photostick'],['lyft','lyft'],...]) -> read console AQ9 -> check list -> const dl=Object.keys(DRY); dl.forEach(d=>SPOOF.add(d)); BQ.push(...dl); worker()
window.DRY={};window.dry=async l=>{KDONE=0;for(const [w,t] of l){nav('/f/search?keyword='+encodeURIComponent('from:"'+w+'"')+'&folders=1');await sleep(2300);for(let i=0;i<5&&!rowsInfo().length&&!noMatch();i++)await sleep(300);const tr=new RegExp(t);const nr=new RegExp('^\\W*[^|]{0,14}'+w.replace(/\W/g,'\\W*'),'i');let last=0;const seen=new Set();for(let i=0;i<8;i++){for(const x of rowsInfo()){const k=x.from+x.txt.slice(0,60);if(seen.has(k))continue;seen.add(k);if(ME(x)||tr.test(x.dom)||!nr.test(x.txt))continue;const a=DRY[x.dom]||(DRY[x.dom]=[0,w+'> '+x.txt.slice(0,50)]);a[0]++;}const sc=scroller();if(!sc)break;if(seen.size==last)break;last=seen.size;sc.scrollTop+=sc.clientHeight*.9;await sleep(350)}}KDONE=1;const L=Object.entries(DRY).map(([d,a])=>a[0]+' '+d+' | '+a[1]);for(let i=0;i<L.length;i+=14)console.log('AQ9 '+L.slice(i,i+14).join(' ## '));console.log('AQ9 END '+L.length)};
// 2) THE TAB SLOWS DOWN after ~25 min (13 s per domain instead of 4 s): save state in sessionStorage, reload, re-create functions with new Function(src)(). Deletes got 3x faster after the reload.
// 3) Faster small-domain sweeps:
window.sweep=new Function('return '+sweep.toString().replace('sleep(2300)','sleep(total>60?2200:1100)').replace('stall<3','stall<2'))();window.sweepD=new Function('return '+sweepD.toString().replace('sleep(900)','sleep(500)').replace('sleep(500);return','sleep(250);return'))();
// 4) Spoofs that write capital I for l (heIp, PIan, lnsurance) can be found by searching those words, but yield is low (~80 total).
