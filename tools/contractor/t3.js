const {chromium}=require('playwright'); const fs=require('fs');
(async()=>{const b=await chromium.launch();
for (const k of process.argv.slice(2)){
 const p=await b.newPage({viewport:{width:1728,height:1000}}); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 await p.goto('file:///home/claude/batch1/outE/test-'+k+'.html'); await p.waitForTimeout(2500);
 const sh=await p.evaluate(()=>document.documentElement.scrollHeight);
 await p.screenshot({path:'shots/E-'+k+'-page.png'});
 const imgs=await p.evaluate(async()=>{ const out={}; const btns=document.querySelectorAll('#logoColours button');
  for(let bi=0;bi<btns.length;bi++){ btns[bi].click(); await new Promise(r=>setTimeout(r,400));
   for(const st of ['overlay','solid','panel']){ state.size='square'; state.style=st; const c=document.createElement('canvas'); c.width=1080;c.height=1080; const cfg=getConfig(); drawFrame(c.getContext('2d'),1080,1080,0.7,cfg); out[bi+'_'+st]=c.toDataURL('image/jpeg',0.8);} }
  return out;});
 for(const [n,d] of Object.entries(imgs)) fs.writeFileSync('shots/E-'+k+'-'+n+'.jpg', Buffer.from(d.split(',')[1],'base64'));
 console.log(k,'scrollH',sh,'errors',JSON.stringify(errs.slice(0,3))); await p.close();}
await b.close();})();
