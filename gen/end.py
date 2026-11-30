IM=["/_blob/9500768495ff9b5ae4fc6973e52d53dd","/_blob/005a113085b26dbfd27e06bdc936dd4b","/_blob/b57963ddc1435cc9eeed070506267399","/_blob/952f1e668d28a22fec6fa2eda147f1b1"]
def P(n): return f"{n:,} won"
def row(n,note,prices,num=None):
    sub=f'<span style="display:block;font-size:13px;color:#5E5A52;margin-top:2px">{note}</span>' if note else ""
    pr="".join(f'<span style="display:block;white-space:nowrap">{(l+" · ") if l else ""}<b>{P(p)}</b></span>' for l,p in prices)
    nm=f'<b style="flex:none;width:26px;color:#7A5A30">{num}</b>' if num else ""
    return f'<div style="display:flex;gap:12px;justify-content:space-between;align-items:flex-start;padding:14px 0;border-top:1px solid var(--line)">{nm}<span style="flex:1 1 auto">{n}{sub}</span><span style="text-align:right">{pr}</span></div>'
def card(t,rows,numbered=False):
    return f'<div style="border:1px solid var(--line);background:#fff;padding:22px 24px 8px;margin-bottom:14px"><h3 style="margin:0 0 6px;font-size:17px;font-weight:600;color:#7A5A30;letter-spacing:.04em">{t}</h3>'+"".join(row(*r,num=(i+1 if numbered else None)) for i,r in enumerate(rows))+'</div>'
def img(u,alt): return f'<img src="{u}" alt="{alt}" style="display:block;width:100%;max-width:560px;height:auto;margin:20px 0 0;background:#EBE3D6">'
def sec(title,ko,note,body,u,alt):
    return (f'<div style="margin-top:56px;padding-top:32px;border-top:1px solid var(--ink)"><h2 class="h2" style="margin-bottom:4px">{title}</h2><p class="ko" style="margin-bottom:12px">{ko}</p>'
      f'<p style="margin:0 0 20px;color:#5E5A52">{note}</p>{body}{img(u,alt)}</div>')
best=[
("Botox xóa nhăn 3 vùng + Skin Botox toàn mặt","Nội địa Hàn độ tinh khiết cao",[("",165000)]),
("Sculptra 1 lọ + Skin Botox toàn mặt","Nội địa Hàn",[("",539000)]),
("Rejuran 2cc + Rejuran HB 1cc + Aqua Peel + chăm sóc làm dịu da","",[("",429000)]),
("JuveLook Skin 3cc + JuveLook Volume 3cc","",[("",385000)]),
("GLA Ampoule (cải thiện đỏ da và nám) + Genesis + LDM 6 phút","",[("",110000)]),
("JuveLook 3cc + Potenza (Pumping) 1 lần","* Chưa bao gồm phí đầu kim",[("",220000)]),
("Rejuran HB 3cc + chăm sóc Cryo 1 lần","",[("",363000)]),
("Onda Lifting 1 lần + Re2O 5cc + Skin Toxin 2cc","",[("",869000)]),
("Filler bọng mắt cười 1cc","Nhập khẩu Mỹ",[("",220000)]),
("Shrink Universe 300 tia + Coolfase 300 tia","",[("",495000)]),
]
s1=sec("Best Pick – Ưu đãi cuối năm & đầu năm mới","베스트 픽","Áp dụng cho cả khách hàng mới và khách hàng cũ. Theo banner: giá đã bao gồm VAT, không phát sinh thêm thuế phí.",card("BOTOX – FILLER – SKIN BOOSTER – NÂNG CƠ",best,True),IM[0],"Banner Best Pick – Ưu đãi cuối năm và đầu năm mới")
s2=sec("Sculptra","스컬프트라","Kích thích collagen – Trẻ hóa cấu trúc da. Tăng sinh collagen tự nhiên, cải thiện độ đàn hồi, săn chắc, làm đầy thể tích và trẻ hóa lâu dài.",card("SCULPTRA",[("Sculptra 1 lọ + Skin Botox toàn mặt","Skin Botox nội địa Hàn",[("",539000)])]),IM[1],"Banner Sculptra")
s3=sec("JuveLook Volume","쥬베룩 볼륨","Cải thiện đường nét và độ đầy cho từng vùng trên khuôn mặt, tăng sinh collagen tự nhiên.",card("JUVELOOK VOLUME",[("JuveLook Volume","1 lọ (8cc)",[("",440000)]),("JuveLook Volume","3 lọ",[("",1210000)])]),IM[2],"Banner JuveLook Volume")
s4=sec("Ultherapy Prime","울쎄라피 프라임","Nâng cơ chuyên sâu, hiệu quả khác biệt. Nâng cơ và săn chắc da cá nhân hóa theo từng gương mặt.",card("ULTHERAPY PRIME",[("Ultherapy Prime 300 tia","",[("",990000)]),("Ultherapy Prime 600 tia","Tặng kèm 2cc Rejuran",[("",1980000)])]),IM[3],"Banner Ultherapy Prime")
html=s1+s2+s3+s4+'<p style="margin:24px 0 0;font-size:14px;color:#5E5A52">Banner Sculptra, JuveLook Volume và Ultherapy Prime không ghi rõ giá đã gồm VAT hay chưa; vui lòng xác nhận với phòng khám khi tư vấn.</p>'
s=open("EventEnd.dc.html").read()
a=s.index('<div class="note"'); b=s.index('</div>',a)+6
s=s[:a]+html+s[b:]
s=s.replace("Ưu đãi chăm sóc da dành riêng cho dịp cuối năm. Chi tiết chương trình và bảng giá đang được cập nhật.","Ưu đãi Botox, Filler, Skin booster và nâng cơ dành riêng cho dịp cuối năm và đầu năm mới.")
s=s.replace('<p class="eyebrow">01/12/2026 ~ 31/12/2026</p>','<p class="eyebrow">01/12/2026 ~ 31/12/2026</p>')
open("EventEnd.dc.html","w").write(s)
