const {chromium}=require('playwright');(async()=>{const T=process.argv[2];const b=await chromium.launch();
await Promise.all([['metas',7],['urina',7],['suplementos',3]].map(async([n,k])=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+`/${n}.html`);await p.evaluate(()=>document.fonts.ready);
for(let h=0;h<=k;h++){await p.evaluate(h=>document.body.dataset.h=h,h);await p.screenshot({path:`${T}/${n}${h}.png`,omitBackground:true})}
console.log(n,await p.evaluate(()=>{const r=document.querySelector('.c').getBoundingClientRect();return [document.querySelector('.s').scrollWidth,Math.round(r.bottom)]}))}));await b.close()})()
