import re
M={"20196":"08c61543e36bd6c4751a3392431f3dd6","20195":"859fd364ef77a10ebb4ae492937d05ed","45585":"a3c0184c0ac5f2c42eab337ef9746873","45477":"83f1e8b51cc49e833e61229c64638339","35343":"8a8186b721cecabacdea2c094e959a4d","32551":"257efb02dd32c741596daf097b944929","31674":"b0e40ec7efb1618a5cc1b8fd71b273a3","25675":"a74bd05826f79ffb6fb30739fcae1828","20254":"6c26a3abcb5ecc3716153dddb4593922","24733":"38a059907b13391ce3a54273b6653040","20250":"5359b1ebd8cb3938a11a6faf9585fea5","20246":"8be63da25f0621d981a42c43d776755a","20941":"f3e70adca34c22e6c82324b5dcd51b98","20269":"b32fa85ff3df453d298c0f1213b52db0","20268":"6315bf0972bade58320ca50f95e57eee","20325":"36bf86d80a448e778821e60911760ddd","26452":"42b408ab6558a6cf5f6c4433effc9881","20266":"75b05a22eecec26488bec0047ae0f11d","20315":"16eb3154f02c8f7bd4ba9f393ecd68b1","20264":"7c940a68c008bad525f748aba589d007"}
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
