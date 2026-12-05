// minify the page (inline JS + CSS) and the Korean table; run by tools/build.py
import {minify} from 'html-minifier-terser';import {minify as tmin} from 'terser';import fs from 'fs';
const [,,src,out,koIn,koOut]=process.argv;
const html=fs.readFileSync(src,'utf8');
const res=await minify(html,{collapseWhitespace:true,conservativeCollapse:true,removeComments:true,minifyCSS:true,
  minifyJS:{compress:{passes:2},mangle:true,format:{ascii_only:false}},keepClosingSlash:true});
fs.writeFileSync(out,res);
const ko=await tmin(fs.readFileSync(koIn,'utf8'),{compress:true,mangle:false});fs.writeFileSync(koOut,ko.code);
