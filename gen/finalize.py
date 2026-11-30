import re,json,glob,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));P=ROOT+'/project/'
HREF={"Ulthera Prime":"ProductUlthera","Onda Lifting":"Product21700","Coolsoniq":"Product41206","Shrink Universe":"Product20169","Inmode":"Product20241","Dia Lifting":"Product20170","Căng chỉ Mint":"Product20242","Căng chỉ mũi":"Product20243","Căng chỉ Tesslift":"Product24063","Căng chỉ nâng trán":"Product25673","Liftera 2":"Product26470","Coolfase":"Product26471","Elravie Re2o":"ProductRe2O"}
HREF.update(json.load(open(ROOT+'/gen/href_extra.json')) if os.path.exists(ROOT+'/gen/href_extra.json') else {})
s=open(P+'Products.dc.html').read()
for name,page in HREF.items():
    if not os.path.exists(P+page+'.dc.html'): continue
    pat=re.compile(r'(\{ name: "%s",[^\n]*?)(?: href: "[^"]*",)?( price:)'%re.escape(name))
    s,n=pat.subn(lambda m:m.group(1)+' href: "/%s.dc.html",'%page+m.group(2),s,count=1)
    if not n: print('no entry',name)
open(P+'Products.dc.html','w').write(s)
c=json.load(open(P+'canvas.json'))
files=sorted((os.path.basename(f) for f in glob.glob(P+'Product[0-9A-Za-z]*.dc.html') if os.path.basename(f)!='Products.dc.html'),key=lambda f:(0 if f=='ProductUlthera.dc.html' else 1 if f=='ProductRe2O.dc.html' else 2,f))
i=0
for f in files:
    nm=re.search(r'<title>(.*?) - Onre',open(P+f).read()).group(1)
    pos=(4080+(i%4)*1360,(i//4)*3600)
    c['boards'][f]={"x":pos[0],"y":pos[1],"w":1280,"h":3400,"title":nm,"expand":"fill","is_interactive":True}
    if f not in c['order']: c['order'].append(f)
    i+=1
json.dump(c,open(P+'canvas.json','w'),ensure_ascii=False)
print(len(files),'product boards')
