const {chromium}=require('playwright');
const [page,out,ts]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1080,height:1350}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('http://localhost:8993/'+page);await p.waitForFunction(()=>window.READY===1,null,{timeout:120000});
console.log(JSON.stringify(await p.evaluate(()=>({DUR,TL,HOLD}))));
for(const t of ts.split(',').map(Number)){await p.evaluate(t=>window.R(t),t);await p.screenshot({path:out+'/t'+t.toFixed(2)+'.jpg',type:'jpeg',quality:80})}
console.log('errs',errs.join('|')||'none');await b.close()})();
