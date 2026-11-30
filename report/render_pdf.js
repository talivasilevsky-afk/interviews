const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+path.resolve(__dirname,'practice-pulse-26.html'),{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:path.resolve(__dirname,'..','Practice-Pulse-26-Report.pdf'),preferCSSPageSize:true,printBackground:true});
const ov=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((s,i)=>{const r=s.getBoundingClientRect();let m=0;s.querySelectorAll('*').forEach(e=>{if(e.closest('.folio'))return;const b=e.getBoundingClientRect();if(b.height)m=Math.max(m,b.bottom-r.top)});return i+1+':'+Math.round(m)}));
console.log('content bottom per page (page h=1123, folio ~1080):',ov.join(' '));await b.close();})();
