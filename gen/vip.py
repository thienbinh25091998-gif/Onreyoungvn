import sys,re,json
sys.path.insert(0,'gen')
import gen
from gen import HEAD,FOOT,e,P
PROG=[("Chương trình VIP 10 tuần trị nám","온리영 기미 VIP 10주 프로그램","Điều trị sắc tố như nám, đốm nâu, tàn nhang, đồi mồi, kèm chăm sóc cao cấp.",2700000,1700000),
("Chương trình VIP 10 tuần trị mụn","온리영 여드름 VIP 10주 프로그램","Cải thiện tận gốc mụn cám, mụn mủ và mụn mãn tính.",2500000,1500000),
("Chương trình VIP 10 tuần trị đỏ mặt","온리영 홍조 VIP 10주 프로그램","Điều trị giãn mao mạch và đỏ mặt, kèm tái tạo da.",2700000,1700000),
("Chương trình VIP 10 tuần thu nhỏ lỗ chân lông","온리영 모공축소 VIP 10주 프로그램","Điều trị tiết bã nhờn quá mức và lỗ chân lông to.",3500000,1990000),
("Chương trình VIP 10 tuần tái tạo sẹo rỗ do mụn","온리영 여드름 흉터 재생 VIP 10주 프로그램","Điều trị sẹo lõm do mụn và da rỗ.",3500000,1990000)]
h=HEAD.replace('Elravie Re2O - Onre','Chương trình VIP - Onre')
f=FOOT.replace('Elravie Re2O','Chương trình VIP').replace('Bạn muốn biết Re2O có phù hợp','Bạn muốn biết chương trình VIP nào phù hợp')
cards=''
for t,ko,d,o,n in PROG:
    cards+='<div style="border:1px solid var(--line);background:#fff;padding:24px;display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;align-items:center;margin-bottom:12px"><div style="flex:1 1 280px"><h3 style="margin:0 0 4px;font-size:18px;font-weight:600">%s</h3><p class="ko" style="margin:0 0 8px">%s</p><p style="margin:0;color:#5E5A52">%s</p></div><div style="text-align:right;white-space:nowrap"><div style="color:#5E5A52;text-decoration:line-through;font-size:14px">%s won</div><div style="font-size:22px;font-weight:600">%s won</div><div style="font-size:13px;color:#7A5A30;font-weight:600">Giảm %s won</div></div></div>\n'%(e(t),ko,e(d),'{:,}'.format(o),'{:,}'.format(n),'{:,}'.format(o-n))
m='<main>\n\n<section class="sec" style="padding-top:clamp(24px,4vw,48px)">\n<div class="wrap">\n<nav class="crumb" aria-label="Đường dẫn"><a href="/Events.dc.html">Sự kiện</a><span aria-hidden="true">/</span><span>Chương trình VIP</span></nav>\n'
m+='<p class="eyebrow">Chương trình thường xuyên</p>\n<h1 class="h1">Chương trình VIP của Onre Young</h1>\n<p class="ko" style="margin:8px 0 20px">온리영 VIP 프로그램</p>\n<p class="lead" style="margin-bottom:12px">Bí quyết thủ thuật riêng của Onre Young dành cho khách VIP: 5 chương trình chăm sóc 10 tuần theo từng vấn đề về da, giá từ 1,500,000 won.</p>\n<img src="/_blob/%s" alt="Chương trình VIP của Onre Young" style="display:block;width:100%%;max-width:960px;height:auto;margin:0 0 24px;background:#EBE3D6">\n<p style="margin:0 0 32px;color:#5E5A52">Giá chưa gồm VAT 10%%. Chương trình diễn ra thường xuyên, không giới hạn thời gian.</p>\n'
m=m
m+=cards
m+='<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:28px"><a class="btn btn-dark" href="/Contact.dc.html">Đặt lịch tư vấn</a><a class="btn btn-line" href="/Events.dc.html">Xem sự kiện khác</a></div>\n'
m+='<p style="margin:28px 0 0;font-size:14px;color:#5E5A52">Nội dung chi tiết từng liệu trình (thủ thuật kèm theo, số buổi) được bác sĩ tư vấn trực tiếp tùy tình trạng da của bạn.</p>\n</div>\n</section>\n\n</main>\n\n'
out=h+m+f
out=re.sub(r'class Component extends DCLogic \{.*?\n\}\n</script>',lambda _:'class Component extends DCLogic {\n  renderVals() {\n    return {};\n  }\n}\n</script>',out,flags=re.S)
open(P+'EventVip.dc.html','w').write(out)
print(len(out),'<main>' in out, out.count('</main>'))
