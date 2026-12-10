import {chromium} from 'playwright';
const F='@import url("https://fonts.googleapis.com/css2?family=Anton&display=swap");';
const A='font-family: Anton, Impact, sans-serif !important; text-transform: uppercase; font-weight: 400 !important; font-style: normal !important; letter-spacing: .012em !important; line-height: 1.04 !important;';
const v1=`${F} #mdxpage .or-hero h1, #mdxpage .or-hero h1 span, .page-header-title { ${A} } #mdxpage .or-hero h1 { font-size: clamp(3rem, 6.6vw, 5.6rem) !important; } .page-header-title { font-size: clamp(2.4rem, 5vw, 3.6rem) !important; }`;
const v2=v1+` #mdxpage h2, #mdxpage .or-h2, .site-navbar-site-title, .site-navbar-site-title * { ${A} } #mdxpage h2, #mdxpage .or-h2 { font-size: clamp(1.7rem, 3vw, 2.3rem) !important; } .site-navbar-site-title, .site-navbar-site-title * { font-size: 1.35rem !important; letter-spacing: .03em !important; }`;
const b=await chromium.launch({channel:'chrome'});
for(const [vn,css] of [['1-titles',v1],['2-all-headings',v2]]) for(const [n,u,y] of [['home','/',0],['home-lower','/',1500],['book','/book',0],['chapter','/book/the-best-medicine',0],['essay','/vision',0]]){
const p=await b.newPage({viewport:{width:1440,height:900}});await p.goto('https://openrevolution.net'+u+'?v='+Date.now(),{waitUntil:'load'});await p.addStyleTag({content:css});await p.waitForTimeout(1800);
await p.screenshot({path:`poster/${vn}-${n}.jpg`,type:'jpeg',quality:78,fullPage:true,clip:{x:0,y,width:1440,height:900}});await p.close()}
await b.close();
