const {chromium}=require('playwright');
(async()=>{const [dir,out,...ts]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('file://'+dir+'/index.html');await p.waitForTimeout(800);
for(const t of ts){await p.evaluate(t=>{window.__timelines.main.seek(+t,false)},t);await p.waitForTimeout(60);await p.screenshot({path:`${out}/f_${t}.jpg`,quality:60,type:'jpeg'});}
console.log(errs.join('\n')||'no errors');await b.close();})();
