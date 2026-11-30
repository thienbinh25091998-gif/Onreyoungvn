import re, json, html, sys, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=ROOT+'/project/'
base=open(P+'ProductRe2O.dc.html').read()
HEAD=base[:base.index('<main>')]
FOOT=base[base.index('<section class="sec dark"'):]
e=lambda s: html.escape(s,quote=False)
def ul(items): return '<ul class="list">\n'+'\n'.join('<li>%s</li>'%e(i) for i in items)+'\n</ul>'
def para(t): return ''.join('<p style="margin:0 0 12px">%s</p>'%e(x.strip()) for x in re.split(r'\n\s*\n|\n',t) if x.strip()) if isinstance(t,str) else ul(t)
def row(t,ko,body): return '<div class="row">\n<h2 class="h2">%s<br><span class="ko">%s</span></h2>\n<div>%s</div>\n</div>\n\n'%(e(t),ko,body)
def money(n): return '{:,} won'.format(n)
def build(d):
    h=HEAD.replace('Elravie Re2O - Onre','%s - Onre'%d['name'])
    f=FOOT.replace('Elravie Re2O',d['name']).replace('Bạn muốn biết Re2O có phù hợp','Bạn muốn biết %s có phù hợp'%d['name'])
    opts=''
    for o in d['opts']:
        name,price=o[0],o[1]; note=o[2] if len(o)>2 else ''
        p=money(price) if price else 'Báo giá khi tư vấn'
        opts+='<div class="opt"><span>%s%s</span><b style="white-space:nowrap">%s</b></div>\n'%(e(name),('<br><small style="color:#5E5A52">%s</small>'%e(note)) if note else '',p)
    prices=[o[1] for o in d['opts'] if o[1]]
    from_=('Từ '+money(min(prices))) if prices else 'Báo giá khi tư vấn'
    facts=''.join('<div class="fact"><span>%s</span><b>%s</b></div>'%(e(a),e(b)) for a,b in d.get('facts',[]))
    m='<main>\n\n<section class="sec" style="padding-top:clamp(24px,4vw,48px)">\n<div class="wrap">\n'
    m+='<nav class="crumb" aria-label="Đường dẫn"><a href="/Products.dc.html">Thủ thuật</a><span aria-hidden="true">/</span><span>%s</span></nav>\n<div class="split">\n'%e(d['name'])
    m+='<div class="ph" style="aspect-ratio:1/1">Ảnh sản phẩm %s</div>\n<div>\n'%e(d['name'])
    m+='<p class="eyebrow">%s</p>\n<h1 class="h1">%s</h1>\n<p class="ko" style="margin:8px 0 20px">%s</p>\n'%(e(d['cat']+(' · '+d['badge'] if d.get('badge') else '')),e(d['name']),d['ko'])
    if d.get('tag'): m+='<p class="lead" style="margin-bottom:28px">%s</p>\n'%e(d['tag'])
    m+='<p style="margin:0 0 4px;font-size:13px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:#7A5A30">Giá</p>\n<p style="margin:0 0 20px;font-size:%s;font-weight:600">%s <span style="font-size:14px;font-weight:400;color:#5E5A52">(chưa gồm VAT)</span></p>\n'%('28px' if prices else '16px',e(from_))
    m+='<div style="margin-bottom:32px">\n'+opts+'</div>\n<div style="display:flex;flex-wrap:wrap;gap:12px">\n<a class="btn btn-dark" href="/Contact.dc.html">Đặt lịch thủ thuật</a>\n<a class="btn btn-line" href="/Contact.dc.html">Tư vấn</a>\n</div>\n</div>\n</div>\n</div>\n</section>\n\n'
    if facts: m+='<section style="padding-bottom:clamp(40px,6vw,80px)">\n<div class="wrap">\n<div class="facts">'+facts+'</div>\n</div>\n</section>\n\n'
    m+='<section style="padding:clamp(24px,4vw,48px) 0 clamp(56px,8vw,104px)">\n<div class="wrap">\n\n'
    S=lambda k:d.get(k)
    if S('summary'): m+=row('Tóm tắt thủ thuật','시술요약',para(d['summary']))
    if S('mech'): m+=row('Nguyên lý','시술원리',para(d['mech']))
    if S('feat'): m+=row('Đặc điểm','시술특징',ul(d['feat']))
    if S('rec'): m+=row('Phù hợp với','추천대상',ul(d['rec']))
    if S('areas'): m+=row('Vùng thực hiện','시술부위',para(d['areas']))
    if S('steps'):
        st=''.join('<div class="step"><b>%02d</b><span>%s</span></div>'%(i+1,e(s)) for i,s in enumerate(d['steps']))
        m+=row('Quy trình','시술과정','<div class="steps">'+st+'</div>')
    if S('effect'): m+=row('Hiệu quả','시술효과',para(d['effect']))
    if S('faq'):
        m+=row('Câu hỏi thường gặp','FAQ','<div style="border-top:1px solid var(--line)">\n<sc-for list="{{ faqs }}" as="f" hint-placeholder-count="%d">\n<div>\n<button class="faqbtn" type="button" aria-expanded="{{ f.isOpen }}" onClick="{{ f.toggle }}"><span>{{ f.q }}</span><i aria-hidden="true">{{ f.mark }}</i></button>\n<sc-if value="{{ f.isOpen }}" hint-placeholder-val="{{ false }}">\n<p style="padding:14px 0 20px;border-bottom:1px solid var(--line);white-space:pre-line">{{ f.a }}</p>\n</sc-if>\n</div>\n</sc-for>\n</div>'%len(d['faq']))
    if S('notice'): m+=row('Lưu ý sau thủ thuật','주의사항',ul(d['notice']))
    m+='</div>\n</section>\n\n'
    sc=''
    if S('faq'):
        sc="""class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { faq: -1 };
  }
  renderVals() {
    const qa = %s;
    return {
      faqs: qa.map((x, i) => {
        const isOpen = this.state.faq === i;
        return { q: x[0], a: x[1], isOpen: isOpen, mark: isOpen ? "\\u2212" : "+", toggle: () => this.setState({ faq: isOpen ? -1 : i }) };
      })
    };
  }
}"""%json.dumps(d['faq'],ensure_ascii=True)
    else:
        sc="class Component extends DCLogic {\n  renderVals() {\n    return {};\n  }\n}"
    out=h+m+f
    out=re.sub(r'class Component extends DCLogic \{.*?\n\}\n</script>',lambda _:sc+'\n</script>',out,flags=re.S)
    out=out.replace('"height":3000','"height":3400')
    fn='Product%s.dc.html'%d['id']
    open(P+fn,'w').write(out)
    return fn
if __name__=='__main__':
    for mod in sys.argv[1:]:
        ns={}
        exec(open(ROOT+'/gen/'+mod).read(),ns)
        for d in ns['DATA']: print(build(d))

def add_faq(fn,faq):
    p=P+fn; s=open(p).read()
    if 'faqs' in s: return
    block=row('Câu hỏi thường gặp','FAQ','<div style="border-top:1px solid var(--line)">\n<sc-for list="{{ faqs }}" as="f" hint-placeholder-count="%d">\n<div>\n<button class="faqbtn" type="button" aria-expanded="{{ f.isOpen }}" onClick="{{ f.toggle }}"><span>{{ f.q }}</span><i aria-hidden="true">{{ f.mark }}</i></button>\n<sc-if value="{{ f.isOpen }}" hint-placeholder-val="{{ false }}">\n<p style="padding:14px 0 20px;border-bottom:1px solid var(--line);white-space:pre-line">{{ f.a }}</p>\n</sc-if>\n</div>\n</sc-for>\n</div>'%len(faq))
    marker='<div class="row">\n<h2 class="h2">Lưu ý sau thủ thuật'
    assert marker in s
    s=s.replace(marker,block+marker,1)
    sc="""class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { faq: -1 };
  }
  renderVals() {
    const qa = %s;
    return {
      faqs: qa.map((x, i) => {
        const isOpen = this.state.faq === i;
        return { q: x[0], a: x[1], isOpen: isOpen, mark: isOpen ? "\\u2212" : "+", toggle: () => this.setState({ faq: isOpen ? -1 : i }) };
      })
    };
  }
}"""%json.dumps(faq,ensure_ascii=True)
    s=re.sub(r'class Component extends DCLogic \{.*?\n\}\n</script>',lambda _:sc+'\n</script>',s,flags=re.S)
    open(p,'w').write(s)
