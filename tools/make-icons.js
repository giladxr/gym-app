// Renders the app icons from the design pack glyph: node tools/make-icons.js
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const root=path.resolve(__dirname,'..');
const glyph=fs.readFileSync(path.join(root,'design-pack/icons/svg/white/chest-press.svg'),'utf8').replace(/^<svg[^>]*>|<\/svg>\s*$/g,'');
const svg=(size,scale)=>{const h=size*scale,w=h*120/132;return `<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="0 0 ${size} ${size}"><rect width="${size}" height="${size}" fill="#6b7f7a"/><g transform="translate(${(size-w)/2} ${(size-h)/2}) scale(${h/132})">${glyph}</g></svg>`};
(async()=>{const b=await chromium.launch();const p=await b.newPage();
 for(const [name,size,scale] of [['icon-192.png',192,.62],['icon-512.png',512,.62],['maskable-512.png',512,.5],['apple-touch-icon.png',180,.62]]){
  await p.setViewportSize({width:size,height:size});await p.setContent(`<body style="margin:0">${svg(size,scale)}</body>`);
  await p.screenshot({path:path.join(root,'icons',name),clip:{x:0,y:0,width:size,height:size}});console.log(name)}
 await b.close()})();
