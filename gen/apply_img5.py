import re
M={"20301":"db685f991c35154f890a9d5602f23635","20282":"c45dec911bab3b2e3a12a9d4959a4337","20278":"41701a0e5098285b54030379ec294c28","20277":"250c3a8587f18696d00270343ae1befc","20276":"f1608e2c056693430fcd41121068a22d","20275":"2668224f104f02305179d7df02eaf883","20274":"7c6f76867c1981add90e93b3db8c049c","20273":"90c35cb9fafe20d214fcd94425aab474","20272":"f723b4807480185a9411373c0f02df7c","20314":"8f5c69394347f872ca5878e4e72ccbed","20289":"8754c0a2a49fb6bf8c90359d2a56440c","20257":"e84fc479e1671257e945ea15654814ef","20256":"4f79dc8aac08cb6abb96e11a09e9f850","20213":"5ff746ceb57788c9bf2bbcf516031a8a","20212":"8620210523b331cc180a66b606e976f5"}
pat=re.compile(r'<div class="ph" style="aspect-ratio:1/1">Ảnh sản phẩm ([^<]*)</div>')
for i,b in M.items():
    f=f"project/Product{i}.dc.html"; s=open(f).read()
    m=pat.search(s)
    if not m: print("NO PH",i); continue
    img=f'<img src="/_blob/{b}" alt="{m.group(1)}" width="768" height="768" style="display:block;width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;background:#EBE3D6">'
    s=pat.sub(lambda _:img,s,1); open(f,"w").write(s)
f="project/Products.dc.html"; s=open(f).read()
for i,b in M.items():
    n=f'href: "/Product{i}.dc.html",'
    if n not in s: print("NO P",i); continue
    s=s.replace(n,n+f' img: "/_blob/{b}",',1)
open(f,"w").write(s)
print(len(re.findall(r'img: "/_blob',s)),"imgs in list")
