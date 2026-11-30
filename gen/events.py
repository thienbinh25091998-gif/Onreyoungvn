import sys,re,json
sys.path.insert(0,'gen')
from gen import HEAD,FOOT,e,P
exec(open('gen/evdata.py').read())
money=lambda n:'{:,} won'.format(n) if n else 'Cần tư vấn'
for ev in EV:
    h=HEAD.replace('Elravie Re2O - Onre',e(ev['title'])+' - Onre')
    f=FOOT.replace('Elravie Re2O','sự kiện này').replace('Bạn muốn biết Re2O có phù hợp','Bạn muốn biết gói nào phù hợp')
    m='<main>\n\n<section class="sec" style="padding-top:clamp(24px,4vw,48px)">\n<div class="wrap">\n<nav class="crumb" aria-label="Đường dẫn"><a href="/Events.dc.html">Sự kiện</a><span aria-hidden="true">/</span><span>%s</span></nav>\n'%e(ev['title'])
    m+='<p class="eyebrow">%s</p>\n<h1 class="h1" style="font-size:clamp(32px,5vw,56px)">%s</h1>\n<p class="ko" style="margin:8px 0 20px">%s</p>\n<p class="lead" style="margin-bottom:12px">%s</p>\n'%(e(ev['when']),e(ev['title']),ev['ko'],e(ev['tag']))
    m+='<img src="/_blob/%s" alt="%s" style="display:block;width:100%%;max-width:960px;height:auto;margin:0 0 24px;background:#EBE3D6">\n'%(json.load(open('gen/evimg.json'))[ev['id']],e(ev['title']))
    m+='<p style="margin:0 0 32px;color:#5E5A52">Giá chưa gồm VAT 10%.</p>\n'
    for t,fr,items in ev['groups']:
        rows=''
        for n,note,p in items:
            rows+='<div style="display:flex;gap:16px;justify-content:space-between;align-items:flex-start;padding:14px 0;border-top:1px solid var(--line)"><span style="flex:1 1 auto">%s%s</span><b style="white-space:nowrap">%s</b></div>\n'%(e(n),('<br><small style="color:#5E5A52">%s</small>'%e(note)) if note else '',money(p))
        head='<div style="display:flex;flex-wrap:wrap;gap:8px 16px;justify-content:space-between;align-items:baseline;margin-bottom:10px"><h2 style="margin:0;font-size:19px;font-weight:600;line-height:1.4">%s</h2>%s</div>'%(e(t),('<span style="font-size:14px;font-weight:600;color:#7A5A30;white-space:nowrap">Từ %s</span>'%money(fr)) if fr else '')
        m+='<div style="border:1px solid var(--line);background:#fff;padding:22px 24px 8px;margin-bottom:14px">%s\n%s</div>\n'%(head,rows)
    m+='<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:28px"><a class="btn btn-dark" href="/Contact.dc.html">Đặt lịch tư vấn</a><a class="btn btn-line" href="/Events.dc.html">Xem sự kiện khác</a></div>\n'
    m+='<p style="margin:28px 0 0;font-size:14px;color:#5E5A52">Giá và nội dung có thể thay đổi theo chính sách của phòng khám; bác sĩ sẽ tư vấn liệu trình phù hợp trực tiếp với bạn.</p>\n</div>\n</section>\n\n</main>\n\n'
    out=h+m+f
    out=re.sub(r'class Component extends DCLogic \{.*?\n\}\n</script>',lambda _:'class Component extends DCLogic {\n  renderVals() {\n    return {};\n  }\n}\n</script>',out,flags=re.S)
    open(P+'Event%s.dc.html'%ev['id'],'w').write(out)
print('ok')
