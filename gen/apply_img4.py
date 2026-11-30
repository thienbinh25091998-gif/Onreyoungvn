import re
M={"20211":"2bb98dfef876aad80932e53451d508d1","20210":"54f2caf0d942754e07abf40f13962fb7","20209":"34c0e9a02473cdbfdaae1d68e4150e2f","20208":"51120f7e61e87e25bc8feac93bc599fb","39813":"f3554c916e9e2681a747182995e45117","35357":"ac3689a5f891902606363791e48a6b22","20205":"ee77f5847d16605cd0dd4a8a9d0efcc7","39812":"6f7fcbba688464b848a63f5a3108ad9c","42713":"01cfd67f563c97741fe8433eb10354d6","39811":"821896b5c38ba19001e56741b5943132","39810":"61aa70f9b94e421ed053e4912a755a66","20178":"3e8576b8908d829cc910e3f5eb405dca","20176":"26c54c6c041ff178427f66c8f798f7d9","20175":"cfcbcd7eddca26c056b7af8f623c75bf","20174":"e046f73e851d33bed87d90c4e02f4101","20173":"a3e8d833614243ddc8d300b03951ef55","20172":"f0a947cc3f37de076c88d3a392f8f0ca","20255":"cfbbbbea33dad643f537eacec8e35ca7","20198":"aa1d4483535696ac0aa495e9e637bda0","20197":"ada4efa66f9e80575339bc91cedeb3e6"}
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
