const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/checkup.html');await p.evaluate(()=>document.fonts.ready);
for(const h of ['x',0,1,2,3]){await p.evaluate(h=>document.body.dataset.h=h,h);await p.screenshot({path:`${process.argv[2]}/f${h}.png`})}
console.log(await p.evaluate(()=>[document.querySelector('.s').scrollWidth,document.querySelector('.c').offsetHeight]));await b.close()})()
