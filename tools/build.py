#!/usr/bin/env python3
"""Build the site from src/: edit src/index.html, then run  python3 tools/build.py  (needs node + npm deps in tools/node_modules).
- the Korean table moves out to ko.js, loaded only in Korean mode
- inline JS/CSS minified into ./index.html
- BUILD stamp written into the page, version.json and the service worker cache name
- vendor/three.min.js rebuilt with only the three.js parts the page uses (tools/three-entry.js)"""
import os,re,subprocess,time,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));T=os.path.join(R,'tools')
if not os.path.isdir(os.path.join(T,'node_modules')):
  subprocess.run(['npm','i','--silent','--no-audit','--no-fund','--prefix',T,'esbuild','three@0.128.0','terser','html-minifier-terser'],check=True)
s=open(os.path.join(R,'src/index.html'),encoding='utf8').read()
b=time.strftime('%Y%m%d%H%M%S',time.gmtime())
a=s.index('const KO={');e=s.index('];',s.index('const KO_RX=',a))+2
ko=s[a:e].replace('const KO={','var KO={',1).replace('const KO_RX=','var KO_RX=',1)
s=s[:a]+"if(typeof KO==='undefined'){window.KO={};window.KO_RX=[];}"+s[e:]
s=re.sub(r"const BUILD='\d+';","const BUILD='%s';"%b,s)
open(os.path.join(T,'_ko.js'),'w',encoding='utf8').write(ko+'\nwindow.KO_OK=1;')
open(os.path.join(T,'_page.html'),'w',encoding='utf8').write(s)
subprocess.run(['node',os.path.join(T,'minify.mjs'),os.path.join(T,'_page.html'),os.path.join(R,'index.html'),os.path.join(T,'_ko.js'),os.path.join(R,'ko.js')],check=True,cwd=T)
os.remove(os.path.join(T,'_ko.js'));os.remove(os.path.join(T,'_page.html'))
open(os.path.join(R,'version.json'),'w').write('{"b":"%s"}'%b)
sw=open(os.path.join(R,'src/sw.js'),encoding='utf8').read().replace('__BUILD__',b);open(os.path.join(R,'sw.js'),'w',encoding='utf8').write(sw)
if '--three' in sys.argv:
  subprocess.run([os.path.join(T,'node_modules/.bin/esbuild'),os.path.join(T,'three-entry.js'),'--bundle','--minify','--format=iife','--global-name=THREE','--target=es2017','--outfile='+os.path.join(R,'vendor/three.min.js'),'--log-level=warning'],check=True,cwd=T)
print('built',b,{f:os.path.getsize(os.path.join(R,f)) for f in ['index.html','ko.js','vendor/three.min.js']})
