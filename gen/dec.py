import re
IMG1="/_blob/eba2e1283b0f2daaab6e5537da652215"
IMG2="/_blob/870b56b58abb077ca6bc8e3b8b20efb8"
def P(n): return f"{n:,} won"
# row: (name, note, [(label, price)])
A=[
("LASER & CHĂM SÓC DA",[
("Pico Toning hoặc Genesis + kem tái tạo da","",[("1 lần",31900)]),
("Gói chăm sóc mụn One-day","Làm sạch bã nhờn toàn mặt + tẩy da chết + lấy nhân mụn + TCA + kê đơn thuốc (chưa bao gồm tiền thuốc) + mặt nạ Modeling",[("1 lần",88000),("3 lần",165000)]),
("Aladdin Peeling toàn mặt","",[("1 lần",88000),("3 lần",165000)]),
("Peeling vùng mũi + Pico Laser tái tạo da","3+3 lần (tổng 6 lần)",[("",198000)]),
("Secret RF điều trị sẹo mụn + Serexo 1cc (MTS) + LDM","",[("",275000)]),
("Pico Toning + Booster Peel","Tặng kèm mặt nạ",[("",99000)]),
("GLA Ampoule + Pico Toning + Genesis + chăm sóc làm dịu da","",[("5 lần",550000),("10 lần",990000)]),
("Gold Toning + Genesis + LDM","",[("5 lần",605000)]),
("Potenza + chăm sóc làm dịu da","Bao gồm tip",[("3 lần",330000)]),
("Triệt râu toàn bộ vùng dưới mặt nam + chăm sóc làm dịu da","5+5 lần (tổng 10 lần). Các vùng triệt xem chi tiết trong ảnh banner.",[("",495000)]),
]),
("SKIN BOOSTER & PHỤC HỒI DA",[
("Filorga NCTF 135 3cc (MTS) + tiêm căng bóng 2cc + LDM","",[("1 lần",220000),("3 lần",495000)]),
("Celexo 3cc (MTS) + LDM làm dịu da + mặt nạ chiết xuất rau má","",[("3 lần",330000)]),
("Filler xóa nhăn trán hoặc cau mày 2cc (nhập khẩu) + Botox xóa nhăn trán hoặc cau mày (nhập khẩu)","",[("",539000)]),
]),
("NÂNG CƠ & TRẺ HÓA",[
("Onda Lifting toàn mặt","",[("",440000)]),
("Double Lifting: Coolfase 300 shots + Liftera 2 Pen 3.000 shots + Skin Botox 1 vùng","Skin Botox nội địa Hàn",[("",550000)]),
("Onda Body 1 vùng + tiêm tan mỡ OnreFat","",[("",660000)]),
("Coolsoniq 3.000 shots + Onda Lifting","",[("",770000)]),
("Tiêm tan mỡ body OnreFat 5 lần + kê đơn thuốc giảm cân","",[("",1100000)]),
("Ultherapy Prime 300 shots + LDM làm dịu da","",[("",990000)]),
]),
]
COMBO=("Combo chăm sóc da 10+1 lần","Tổng 11 lần",495000,[
("Aqua Peel","làm sạch bã nhờn, tế bào chết và làm dịu da."),
("Booster Peel","loại bỏ tế bào chết, dưỡng sáng da."),
("Iontophoresis","điện di dưỡng chất + chăm sóc làm dịu da bằng LED."),
("O2Derm Ampoule","chăm sóc da bằng oxy, cấp ẩm."),
("Plafill","cải thiện bã nhờn, lỗ chân lông và loại bỏ tế bào chết nhẹ nhàng."),
])
B=[
("BOTOX & ĐIỀU TRỊ SẮC TỐ",[
("Botox xóa nhăn 1 vùng","Nội địa Hàn",[("",6490)]),
("Botox xóa nhăn 2+3 vùng","Tổng 5 vùng, Premium nhập khẩu",[("",165000)]),
("Botox gọn hàm 50U","Premium nhập khẩu",[("",88000)]),
("Botox gọn hàm + tuyến nước bọt","Premium nội địa Hàn",[("",99000)]),
("Botox body 200U","Vai, bắp chân hoặc bắp tay – Premium nội địa Hàn",[("",154000)]),
("Skin Botox toàn mặt + Aqua Peel + chăm sóc làm dịu da","Premium nội địa Hàn nồng độ cao",[("",154000)]),
("Laser Pico 532","Điều trị đốm nâu, đồi mồi, tàn nhang toàn mặt",[("",275000)]),
]),
("FILLER",[
("Filler nhập khẩu 1cc","Áp dụng cho tất cả các vùng",[("",187000)]),
("Filler môi + khóe môi 1cc","Nội địa Hàn, bao gồm 1 lần tiêm dặm",[("",275000)]),
("Filler má trước hoặc rãnh cười 2+2cc","Tổng 4cc, nội địa Hàn",[("",429000)]),
]),
("SKIN BOOSTER & COLLAGEN BOOSTER",[
("UltraCol vùng mắt","Thêm Eye Rejuran 1cc: +110,000 won",[("1 lần",165000),("3 lần",385000)]),
("Fraxel Laser + JuveLook 2cc + LDM làm dịu da","Thêm JuveLook 1cc: +55,000 won",[("",275000)]),
("Rejuran 2cc + JuveLook 2cc + chăm sóc làm dịu da","",[("1 lần",319000),("2 lần",550000)]),
("JuveLook Volume 1 vial","",[("",440000)]),
("Radiesse 1 ống","",[("",660000)]),
]),
("NÂNG CƠ & GIẢM MỠ",[
("Inmode Fx 1 vùng + tiêm tan mỡ 15cc","",[("",108900)]),
("Tiêm tan mỡ OnreFat 10cc","Không chứa steroid",[("3 lần",220000)]),
("Latigen 2cc + Eye Shrink 100 shots","",[("",429000)]),
("Căng chỉ Mint 12 sợi + Botox gọn hàm 50U","Premium nội địa Hàn",[("",880000)]),
("Ultherapy Prime 300 shots + Coolsoniq 5.000 shots","",[("",1859000)]),
]),
]
def row(n,note,prices):
    sub=f'<span style="display:block;font-size:13px;color:#5E5A52;margin-top:2px">{note}</span>' if note else ""
    pr="".join(f'<span style="display:block;white-space:nowrap">{(l+" · ") if l else ""}<b>{P(p)}</b></span>' for l,p in prices)
    return f'<div style="display:flex;gap:16px;justify-content:space-between;align-items:flex-start;padding:14px 0;border-top:1px solid var(--line)"><span style="flex:1 1 auto">{n}{sub}</span><span style="text-align:right">{pr}</span></div>'
def card(t,rows):
    return f'<div style="border:1px solid var(--line);background:#fff;padding:22px 24px 8px;margin-bottom:14px"><h3 style="margin:0 0 6px;font-size:17px;font-weight:600;color:#7A5A30;letter-spacing:.04em">{t}</h3>'+"".join(row(*r) for r in rows)+'</div>'
def sec(title,ko,vat,img,alt,cards,extra=""):
    return (f'<div style="margin-top:56px;padding-top:32px;border-top:1px solid var(--ink)"><h2 class="h2" style="margin-bottom:4px">{title}</h2><p class="ko" style="margin-bottom:12px">{ko}</p>'
      f'<p style="margin:0 0 20px;color:#5E5A52">{vat}</p>'+"".join(cards)+extra+
      f'<img src="{img}" alt="{alt}" style="display:block;width:100%;max-width:720px;height:auto;margin:24px 0 0;background:#EBE3D6"></div>')
cA=[card(t,r) for t,r in A]
t,l,p,items=COMBO
combo=('<div style="border:1px solid var(--line);background:#fff;padding:22px 24px 20px;margin-bottom:14px"><h3 style="margin:0 0 6px;font-size:17px;font-weight:600;color:#7A5A30;letter-spacing:.04em">COMBO CHĂM SÓC DA 10+1 LẦN</h3>'
 f'<div style="display:flex;gap:16px;justify-content:space-between;padding:14px 0;border-top:1px solid var(--line)"><span>{l}</span><b style="white-space:nowrap">{P(p)}</b></div>'
 '<p style="margin:0 0 6px;font-weight:600">Các phương pháp chăm sóc bao gồm:</p><ul class="list">'+"".join(f'<li><b>{a}:</b> {b}</li>' for a,b in items)+'</ul></div>')
cB=[card(t,r) for t,r in B]
html=(sec("Holiday Event – Giá trải nghiệm","홀리데이 이벤트","Theo banner của chương trình: toàn bộ giá dưới đây đã bao gồm 10% VAT.",IMG2,"Banner Holiday Event tháng 12 – Giá trải nghiệm",cB)
 +sec("Chương trình ưu đãi đặc biệt","특별 혜택 프로그램","Banner của chương trình này không ghi rõ giá đã gồm VAT hay chưa; vui lòng xác nhận với phòng khám khi tư vấn.",IMG1,"Banner Chương trình ưu đãi đặc biệt tháng 12",cA,combo))
s=open("EventDec.dc.html").read()
a=s.index('<div class="note"'); b=s.index('</div>',a)+6
s=s[:a]+html+s[b:]
s=s.replace("Chăm sóc làn da từ sớm để rạng rỡ đón Tết. Chi tiết chương trình và bảng giá đang được cập nhật.","Chăm sóc làn da từ sớm để rạng rỡ đón Tết. Dưới đây là bảng giá chi tiết của hai chương trình ưu đãi tháng 12.")
s=s.replace('<p style="margin:28px 0 0;font-size:14px;color:#5E5A52">Giá và nội dung','<p style="margin:28px 0 0;font-size:14px;color:#5E5A52">Giá và nội dung')
open("EventDec.dc.html","w").write(s)
