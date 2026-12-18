# -*- coding: utf-8 -*-
# Trang Liên hệ, Câu hỏi thường gặp, Tài nguyên và 4 tài liệu in được.
# Được build.py exec sau dich_vu_con.py, dùng chung biến toàn cục (page, page_hero, consult, faq_html, I, A, C ...).

# =====================================================================
# LIÊN HỆ
# =====================================================================
MAP_Q = "Khu+%C4%91%C3%B4+th%E1%BB%8B+Vi%E1%BB%87t+H%C6%B0ng,+Long+Bi%C3%AAn,+H%C3%A0+N%E1%BB%99i"
lh_body = f'''
<main id="noi-dung" tabindex="-1">
{page_hero("Liên hệ", "Liên~hệ BGM", "Gọi hotline, nhắn Zalo, gửi email hoặc để lại thông tin ở biểu~mẫu cuối trang. BGM sẽ liên hệ lại để trao đổi về bài~toán của doanh~nghiệp.", "Gửi thông tin", [("thong-tin", "Thông tin liên hệ"), ("ban-do", "Khu vực văn phòng"), ("dang-ky", "Biểu mẫu liên hệ")])}

<section class="section section--white" id="thong-tin" aria-labelledby="tt-title"><div class="container contact-grid">
  <div>
    <div class="section-head" data-reveal><p class="eyebrow">Thông tin liên hệ</p><h2 id="tt-title">Kênh liên~hệ trực~tiếp</h2></div>
    <div class="contact-cards" data-reveal style="--i:1">
      <div class="contact-card">{I["phone"]}<div><h3>Hotline</h3><a href="tel:{TEL}">{PHONE}</a><small>Gọi trực tiếp để trao đổi nhanh.</small></div></div>
      <div class="contact-card">{I["chat"]}<div><h3>Zalo</h3><a href="{ZALO}" target="_blank" rel="noopener">{PHONE}</a><small>Nhắn tin hoặc gửi tài liệu qua Zalo.</small></div></div>
      <div class="contact-card">{I["mail"]}<div><h3>Email</h3><a href="mailto:{EMAIL}">{EMAIL}</a><small>Phù hợp khi cần gửi mô tả bài toán chi tiết.</small></div></div>
      <div class="contact-card">{I["pin"]}<div><h3>Địa chỉ</h3><p>{ADDRESS}</p><small>Vui lòng hẹn trước khi đến làm việc trực tiếp.</small></div></div>
      <div class="contact-qr"><img src="{ZALO_QR}" width="485" height="480" alt="Mã QR Zalo số {PHONE}" loading="lazy"><p><b>Quét mã bằng Zalo</b><br>để nhắn tin cho BGM qua số {PHONE}.</p></div>
    </div>
  </div>
  <div id="ban-do" data-reveal style="--i:2">
    <div class="map"><iframe src="https://www.google.com/maps?q={MAP_Q}&amp;output=embed" title="Bản đồ khu vực Khu đô thị Việt Hưng, Hà Nội" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
    <p class="map-note">Bản đồ chỉ khu vực Khu đô thị Việt Hưng, không phải vị trí chính xác của văn phòng.</p>
  </div>
</div></section>

{consult("khac", "Để lại thông~tin, BGM sẽ liên~hệ lại", "Anh/chị mô tả ngắn nhu cầu hoặc câu hỏi. BGM sẽ gọi lại hoặc nhắn Zalo để trao đổi.", btn="Gửi thông tin", eyebrow="Biểu mẫu liên hệ")}
</main>
'''
page("Liên hệ BGM: hotline, Zalo, email, bản đồ | BGM",
     f"Liên hệ BGM qua hotline {PHONE}, Zalo, email {EMAIL} hoặc biểu mẫu. Văn phòng tại {ADDRESS}.",
     lh_body, "lh", ("Gửi thông tin", "#dang-ky"), "Liên hệ", path=LH_PAGE, crumbs=[("Liên hệ", LH_PAGE)],
     ld=[{"@type": "ContactPage", "@id": SITE + LH_PAGE + "#trang", "url": SITE + LH_PAGE, "name": "Liên hệ BGM", "inLanguage": "vi",
          "about": {"@id": SITE + "/#org"}}])

# =====================================================================
# CÂU HỎI THƯỜNG GẶP
# =====================================================================
def _field(k):
    return next(f for f in FIELDS if f[0] == k)

_mang = [f[1] for f in FIELDS]
faq_chung = [
    ("BGM làm việc với doanh nghiệp ở những mảng nào?",
     "BGM có " + str(len(_mang)) + " mảng dịch vụ: " + ", ".join(m[0].lower() + m[1:] for m in _mang) +
     ". Mỗi mảng có các gói cụ thể, xem ở trang từng dịch vụ."),
    ("Chưa rõ doanh nghiệp cần gì thì nên bắt đầu từ đâu?",
     f"Bắt đầu bằng bước khám sức khỏe doanh nghiệp: {KHAM_FORMAT[0].lower() + KHAM_FORMAT[1:]} Thời lượng: {KHAM_DURATION[0].lower() + KHAM_DURATION[1:]} Chi phí: {KHAM_PRICE[0].lower() + KHAM_PRICE[1:]} Kết quả là bản đồ ưu tiên: việc nào làm trước, việc nào để sau."),
    ("BGM-OS là gì?",
     "Là phương pháp BGM dùng để khám và xây hệ thống quản trị: bước khám sức khỏe doanh nghiệp, 5 trụ quản trị và 10 công cụ, áp dụng theo giai đoạn phát triển của doanh nghiệp. AI có mặt ở mọi giai đoạn."),
    ("Liên hệ BGM bằng cách nào?",
     f"Gọi hotline {PHONE}, nhắn Zalo cùng số, gửi email {EMAIL} hoặc điền biểu mẫu trên website. Văn phòng tại {ADDRESS}."),
    ("Thông tin gửi qua biểu mẫu được dùng thế nào?",
     "BGM dùng thông tin anh/chị gửi để liên hệ và trao đổi theo đúng nhu cầu đã nêu. Chi tiết về cách thu thập và lưu giữ có trong Chính sách bảo mật của BGM."),
]

def _pick(lst, words):
    return [x for x in lst if any(w in x[0] for w in words)]
def _drop(lst, words):
    return [x for x in lst if not any(w in x[0] for w in words)]
def _cost(lst, noun):
    return [(q.replace("Chi phí được tính", f"Chi phí {noun} được tính"), a) for q, a in lst]

KW_BM = ["Chi phí được tính", "tài liệu nội bộ", "dữ liệu nội bộ", "thu phí ứng viên"]
faq_bm = [("Khám sức khỏe doanh nghiệp có mất phí không?", f"{KHAM_PRICE} Sau buổi khám, doanh nghiệp tự quyết định có triển khai tiếp hay không.")] + \
    _cost(_pick(faqs_tv, KW_BM), "tư vấn quản trị") + _cost(_pick(faqs_dt, KW_BM), "đào tạo") + \
    (_cost(_pick(faqs_td, KW_BM), "tuyển dụng cấp cao") if SHOW_RECRUIT else []) + _pick(faqs_ai, KW_BM)

FAQ_GROUPS = [("chung", "Về BGM và cách bắt đầu", faq_chung, None),
              ("chi-phi-bao-mat", "Chi phí và bảo mật thông tin", faq_bm, None),
              ("tu-van-quan-tri", _field("tvqt")[1], _drop(faqs_tv, KW_BM), _field("tvqt")[3]),
              ("dao-tao", _field("dt")[1], _drop(faqs_dt, KW_BM), _field("dt")[3])]
if SHOW_RECRUIT:
    FAQ_GROUPS.append(("tuyen-dung", _field("td")[1], _drop(faqs_td, KW_BM), _field("td")[3]))
FAQ_GROUPS.append(("giai-phap-ai", _field("ai")[1], _drop(faqs_ai, KW_BM), _field("ai")[3]))

faq_all = [x for g in FAQ_GROUPS for x in g[2]]
faq_nav = "".join(f'<a href="#{gid}">{t}</a>' for gid, t, _, _ in FAQ_GROUPS)
faq_groups = "".join(f'''<div class="faq-group" id="{gid}" data-reveal><h2>{t}</h2><div class="faq">{faq_html(fs)}</div>{f'<a class="link-arrow" href="{href}">Xem trang {t} {A}</a>' if href else ""}</div>''' for gid, t, fs, href in FAQ_GROUPS)
faq_body = f'''
<main id="noi-dung" tabindex="-1">
{page_hero("Câu hỏi thường gặp", "Câu~hỏi thường~gặp", "Giải đáp ngắn về cách BGM làm việc, chi~phí, bảo~mật thông~tin và từng mảng dịch~vụ. Chưa thấy câu~hỏi của anh/chị, hãy gửi ở biểu~mẫu cuối trang.", "Đặt câu hỏi khác", [(g[0], g[1]) for g in FAQ_GROUPS])}

<section class="section section--white" aria-label="Danh sách câu hỏi"><div class="container">
  <nav class="faq-nav" aria-label="Nhóm câu hỏi">{faq_nav}</nav>
  {faq_groups}
</div></section>

{consult("khac", "Chưa thấy câu~trả~lời anh/chị cần?", "Gửi câu hỏi ở đây. BGM sẽ liên hệ lại để trao đổi cụ thể theo tình hình doanh nghiệp.", btn="Gửi câu hỏi", eyebrow="Đặt câu hỏi")}
</main>
'''
page("Câu hỏi thường gặp về dịch vụ BGM | BGM",
     "Giải đáp về cách BGM làm việc, chi phí, bảo mật thông tin, tư vấn quản trị, đào tạo, tuyển dụng cấp cao và giải pháp AI.",
     faq_body, "", ("Đặt câu hỏi", "#dang-ky"), "Đặt câu hỏi", path=FAQ_PAGE, crumbs=[("Câu hỏi thường gặp", FAQ_PAGE)], faqs=faq_all)

# =====================================================================
# TÀI LIỆU IN ĐƯỢC (noindex, không vào sitemap)
# =====================================================================
def _rows(items, cols=3):
    """Bảng kiểm: mỗi dòng có ô đánh dấu theo số cột điểm."""
    return "".join(f'<tr><td>{i}</td><td>{t}</td>' + '<td class="box"></td>' * cols + '</tr>' for i, t in items)

def _table(head, body):
    return f'<div class="doc-wrap"><table class="doc-table"><thead><tr>{"".join(f"<th>{h}</th>" for h in head)}</tr></thead><tbody>{body}</tbody></table></div>'

# ---- 1. Checklist hệ thống nhân sự ----
HR_GROUPS = [
 ("Cơ cấu tổ chức và phân quyền", [
   "Có sơ đồ tổ chức cập nhật trong 12 tháng gần nhất, ai cũng biết mình báo cáo cho ai.",
   "Chức năng, nhiệm vụ của từng phòng ban được viết thành văn bản, không chồng chéo.",
   "Có bảng phân quyền: ai đề xuất, ai duyệt, ai được biết cho các quyết định chính (chi tiêu, tuyển dụng, giá bán).",
   "Chủ doanh nghiệp không phải tự duyệt các việc thường ngày đã có quy định.",
   "Có định biên nhân sự theo phòng ban, tuyển thêm người phải đối chiếu định biên."]),
 ("Mô tả công việc và tiêu chuẩn chức danh", [
   "Mỗi chức danh có bản mô tả công việc (JD) được cấp quản lý và người giữ vị trí cùng xác nhận.",
   "JD ghi rõ kết quả đầu ra, không chỉ liệt kê đầu việc.",
   "JD có tiêu chuẩn năng lực và mức yêu cầu, dùng được khi tuyển dụng và đánh giá.",
   "JD được rà lại khi cơ cấu hoặc chiến lược thay đổi.",
   "Người mới nhận JD ngay trong tuần đầu làm việc."]),
 ("Mục tiêu và đánh giá hiệu suất", [
   "Mục tiêu năm của công ty được chia xuống phòng ban và từng vị trí quản lý.",
   "Mỗi vị trí chủ chốt có 3 đến 7 chỉ số đo kết quả, có công thức và nguồn số liệu rõ.",
   "Kỳ đánh giá diễn ra đúng lịch, có trao đổi một-một giữa quản lý và nhân viên.",
   "Kết quả đánh giá được dùng cho lương thưởng, đào tạo hoặc bổ nhiệm, không để trên giấy.",
   "Quản lý được hướng dẫn cách đặt mục tiêu và phản hồi, không tự làm theo cảm tính."]),
 ("Lương, thưởng và đãi ngộ", [
   "Có thang bảng lương và quy chế lương thưởng bằng văn bản, nhân viên được phổ biến.",
   "Mức lương của từng vị trí dựa trên giá trị công việc, không chỉ dựa trên thương lượng lúc tuyển.",
   "Có so sánh với mặt bằng thị trường cho các vị trí khó tuyển trong 12 tháng gần nhất.",
   "Phần thưởng gắn với kết quả công việc theo công thức nhân viên hiểu được.",
   "Quỹ lương được lập kế hoạch theo năm và theo dõi theo tỷ lệ trên doanh thu hoặc lợi nhuận."]),
 ("Tuyển dụng và hội nhập", [
   "Mỗi yêu cầu tuyển dụng có phê duyệt và đối chiếu định biên trước khi đăng tin.",
   "Phỏng vấn theo bộ câu hỏi và tiêu chí chấm điểm thống nhất, không chỉ dựa vào ấn tượng.",
   "Có chương trình hội nhập cho người mới: người kèm, mục tiêu 30 ngày, 60 ngày, 90 ngày.",
   "Đánh giá thử việc dựa trên mục tiêu đã giao từ đầu.",
   "Theo dõi được tỷ lệ nghỉ việc trong năm đầu và lý do nghỉ."]),
 ("Đào tạo, phát triển và kế nhiệm", [
   "Có kế hoạch đào tạo năm dựa trên khoảng trống năng lực, không chỉ theo đề xuất tự phát.",
   "Quản lý cấp trung được đào tạo kỹ năng quản lý trước hoặc ngay khi được bổ nhiệm.",
   "Đã xác định người kế nhiệm tiềm năng cho các vị trí chủ chốt.",
   "Kiến thức quan trọng được ghi lại thành quy trình, tài liệu, không chỉ nằm trong đầu một người.",
   "Có lộ trình thăng tiến để nhân viên giỏi thấy được bước tiếp theo."]),
]
def _hr_tables():
    out, n = "", 0
    for gi, (g, items) in enumerate(HR_GROUPS):
        rows = []
        for t in items:
            n += 1; rows.append((n, t))
        out += f'<h3>{gi + 1}. {g}</h3>' + _table(["#", "Tiêu chí", "0", "1", "2"], _rows(rows)) + \
               '<p class="doc-score-line">Điểm nhóm: ......... / 10</p>'
    return out

DOC_HR = f'''
<h2>Cách dùng</h2>
<p>Bảng kiểm gồm 6 nhóm, mỗi nhóm 5 tiêu chí. Chấm từng tiêu chí theo thực tế đang vận hành, không theo việc đã có trên giấy:</p>
<div class="doc-score">
  <div><b>0 điểm</b><span>Chưa có.</span></div>
  <div><b>1 điểm</b><span>Đã có nhưng chưa dùng đều, chưa cập nhật, hoặc chỉ một vài bộ phận làm.</span></div>
  <div><b>2 điểm</b><span>Đã có, đang dùng đều và được cập nhật.</span></div>
</div>
<p>Nên để 2 đến 3 người cùng chấm độc lập (ví dụ chủ doanh nghiệp, người phụ trách nhân sự, một quản lý cấp trung) rồi so kết quả. Những tiêu chí chấm lệch nhau nhiều thường là chỗ cần nói chuyện trước tiên.</p>

<h2>Bảng kiểm</h2>
{_hr_tables()}

<h2>Đọc kết quả</h2>
<h3>Theo từng nhóm (tối đa 10 điểm)</h3>
<div class="doc-score">
  <div><b>0 – 4 điểm</b><span>Nhóm cần ưu tiên. Doanh nghiệp đang vận hành nhóm này chủ yếu bằng kinh nghiệm cá nhân.</span></div>
  <div><b>5 – 7 điểm</b><span>Đã có nền tảng nhưng chưa đồng bộ. Cần chuẩn hóa và gắn với các nhóm khác.</span></div>
  <div><b>8 – 10 điểm</b><span>Đang vận hành ổn. Duy trì, rà lại định kỳ khi doanh nghiệp thay đổi quy mô.</span></div>
</div>
<h3>Thứ tự xử lý gợi ý</h3>
<p>Các nhóm phụ thuộc vào nhau theo thứ tự: cơ cấu và phân quyền, rồi mô tả công việc, rồi mục tiêu và đánh giá, rồi lương thưởng. Nếu nhóm 1 hoặc 2 thấp điểm, nên xử lý trước khi làm lại lương thưởng; làm ngược lại thường phải sửa nhiều lần.</p>
<p>Tuyển dụng, đào tạo và kế nhiệm có thể cải thiện song song, nhưng sẽ hiệu quả hơn khi JD và tiêu chuẩn năng lực đã rõ.</p>

<h2>Ghi chú sau khi chấm</h2>
{_table(["Nội dung", "Ghi chú"], "".join(f'<tr><td>{t}</td><td class="fill" style="height:3.2rem"></td></tr>' for t in ["3 tiêu chí thấp điểm nhất", "Tiêu chí có điểm chấm lệch nhau nhiều nhất", "Việc làm ngay trong 30 ngày", "Người phụ trách và hạn"]))}
'''

# ---- 2. Mẫu mô tả công việc ----
DOC_JD = f'''
<h2>Cách dùng</h2>
<p>Mẫu này nối 3 thứ thường bị tách rời: việc phải làm, kết quả phải đạt (KPI) và năng lực cần có. Một bản JD tốt dùng được cho cả tuyển dụng, đánh giá hiệu suất và đào tạo. Điền các ô trống, phần chữ nghiêng là hướng dẫn, xóa khi hoàn thiện.</p>
<ul class="doc-list">
  <li>Viết trách nhiệm theo kết quả đầu ra: "Đảm bảo..." hoặc "Đạt...", không chỉ "Thực hiện...".</li>
  <li>Mỗi trách nhiệm chính có ít nhất một chỉ số đo được, có nguồn số liệu.</li>
  <li>5 đến 8 trách nhiệm chính là đủ; nhiều hơn thường là đang liệt kê đầu việc.</li>
  <li>Người giữ vị trí và quản lý trực tiếp cùng đọc và xác nhận.</li>
</ul>

<h2>1. Thông tin chung</h2>
{_table(["Mục", "Nội dung"], "".join(f'<tr><td>{t}</td><td class="fill"></td></tr>' for t in ["Chức danh", "Phòng ban / bộ phận", "Báo cáo trực tiếp cho", "Quản lý trực tiếp (số người, chức danh)", "Nơi làm việc", "Ngày ban hành / phiên bản"]))}

<h2>2. Mục đích của vị trí</h2>
<p><em>1 đến 2 câu: vị trí này tồn tại để tạo ra kết quả gì cho doanh nghiệp. Ví dụ: "Đảm bảo doanh thu và công nợ của khu vực phía Bắc đạt kế hoạch, với đội bán hàng ổn định".</em></p>
<p style="border-bottom:1px dotted rgba(10,34,64,.4);height:2.4rem"></p>

<h2>3. Trách nhiệm chính và chỉ số đo</h2>
{_table(["#", "Trách nhiệm chính (kết quả đầu ra)", "Chỉ số đo (KPI)", "Tỷ trọng"], "".join(f'<tr><td>{i}</td><td class="fill" style="height:2.6rem"></td><td class="fill"></td><td style="width:5rem"></td></tr>' for i in range(1, 7)) + '<tr><td></td><td colspan="2"><b>Tổng</b></td><td><b>100%</b></td></tr>')}
<p><em>Ví dụ một dòng cho vị trí Trưởng phòng kinh doanh: Trách nhiệm "Đạt doanh thu thuần theo kế hoạch quý của phòng"; KPI "Tỷ lệ doanh thu thuần thực hiện so với kế hoạch, lấy từ báo cáo kế toán"; tỷ trọng 30%.</em></p>

<h2>4. Quyền hạn</h2>
{_table(["Loại quyết định", "Được tự quyết", "Đề xuất, cấp trên duyệt"], "".join(f'<tr><td>{t}</td><td class="fill"></td><td class="fill"></td></tr>' for t in ["Chi tiêu, thanh toán (hạn mức)", "Tuyển dụng, cho nghỉ việc trong bộ phận", "Giá bán, chiết khấu, điều khoản với khách hàng", "Phân công, điều chuyển nhân sự trong bộ phận"]))}
<p><em>Quyền hạn nên khớp với bảng phân quyền chung của công ty.</em></p>

<h2>5. Mối quan hệ công việc</h2>
{_table(["Bên trong công ty", "Bên ngoài công ty"], '<tr><td class="fill" style="height:4rem"></td><td class="fill"></td></tr>')}

<h2>6. Yêu cầu năng lực</h2>
<p>Mức yêu cầu theo thang 1 đến 5: 1 là biết cơ bản, 3 là làm độc lập được, 5 là hướng dẫn được người khác và xử lý tình huống khó. Ghi biểu hiện cụ thể để người tuyển và người đánh giá hiểu giống nhau.</p>
{_table(["Năng lực", "Nhóm", "Mức yêu cầu (1–5)", "Biểu hiện mong đợi"], "".join(f'<tr><td>{t}</td><td>{g}</td><td></td><td class="fill"></td></tr>' for t, g in [("", "Cốt lõi"), ("", "Cốt lõi"), ("", "Quản lý"), ("", "Quản lý"), ("", "Chuyên môn"), ("", "Chuyên môn")]))}
<p><em>Cốt lõi: áp dụng cho mọi người trong công ty, thường lấy từ giá trị văn hóa. Quản lý: dành cho người có quản lý trực tiếp. Chuyên môn: riêng cho nghề.</em></p>

<h2>7. Tiêu chuẩn tối thiểu</h2>
{_table(["Tiêu chuẩn", "Yêu cầu"], "".join(f'<tr><td>{t}</td><td class="fill"></td></tr>' for t in ["Trình độ, chuyên ngành", "Kinh nghiệm (số năm, lĩnh vực, cấp bậc)", "Chứng chỉ bắt buộc (nếu có)", "Ngoại ngữ, công cụ"]))}

<h2>8. Xác nhận</h2>
{_table(["Người giữ vị trí", "Quản lý trực tiếp", "Phụ trách nhân sự"], '<tr><td style="height:5rem"></td><td></td><td></td></tr>')}

<h2>Lỗi hay gặp</h2>
<ul class="doc-list">
  <li>Sao chép JD từ mạng, không khớp với cách công ty đang phân việc.</li>
  <li>KPI trong JD khác với KPI dùng khi đánh giá cuối kỳ.</li>
  <li>Yêu cầu năng lực chỉ có tên ("giao tiếp tốt") mà không có mức và biểu hiện.</li>
  <li>Viết xong rồi để đó, không rà lại khi vị trí thay đổi phạm vi.</li>
</ul>
'''

# ---- 3. Checklist triển khai lương 3P ----
P3_PHASES = [
 ("Chuẩn bị", [
   "Ban lãnh đạo thống nhất mục tiêu của việc làm lương 3P (giữ người giỏi, công bằng nội bộ, gắn với kết quả...).",
   "Lập nhóm dự án: người quyết định, người phụ trách nhân sự, kế toán tiền lương, đại diện quản lý.",
   "Thu thập dữ liệu: danh sách nhân sự, chức danh, lương và phụ cấp hiện tại, thưởng 12 tháng gần nhất.",
   "Rà soát cơ cấu tổ chức và danh mục chức danh; gộp các chức danh trùng nội dung.",
   "Mỗi chức danh đã có mô tả công việc đủ để đánh giá."]),
 ("P1: Giá trị vị trí", [
   "Chọn phương pháp đánh giá giá trị công việc và bộ yếu tố chấm điểm (kiến thức, trách nhiệm, tác động, điều kiện làm việc...).",
   "Hội đồng chấm điểm từng chức danh, đối chiếu chéo giữa các phòng ban.",
   "Xếp chức danh vào ngạch, bậc theo điểm.",
   "Đối chiếu với mặt bằng lương thị trường cho các vị trí chủ chốt và khó tuyển."]),
 ("P2: Năng lực cá nhân", [
   "Có khung năng lực hoặc tiêu chí năng lực cho từng nhóm chức danh.",
   "Quy định cách đánh giá năng lực để xếp bậc trong ngạch (ai đánh giá, bằng chứng gì).",
   "Đánh giá năng lực toàn bộ nhân sự hiện tại để xếp bậc ban đầu."]),
 ("P3: Hiệu suất", [
   "Mỗi vị trí có chỉ số kết quả và cách tính rõ ràng.",
   "Xác định phần lương, thưởng biến đổi theo kết quả và công thức tính.",
   "Thống nhất kỳ đánh giá (tháng, quý, năm) và nguồn số liệu."]),
 ("Thang bảng lương và chi phí", [
   "Thiết kế thang bảng lương: khoảng lương mỗi ngạch, số bậc, chênh lệch giữa các bậc.",
   "Đối chiếu mức lương thấp nhất với lương tối thiểu vùng hiện hành.",
   "Mô phỏng quỹ lương mới so với quỹ lương hiện tại, theo từng phòng ban.",
   "Xử lý các trường hợp đang hưởng cao hơn hoặc thấp hơn khung mới (bảo lưu, lộ trình điều chỉnh).",
   "Ban lãnh đạo duyệt mức chi phí tăng thêm và lộ trình áp dụng."]),
 ("Quy chế và truyền thông", [
   "Soạn quy chế lương thưởng: nguyên tắc, cách xếp ngạch bậc, nâng bậc, cách tính thưởng.",
   "Tham khảo ý kiến tổ chức đại diện người lao động tại cơ sở (nếu có) và công bố công khai thang bảng lương trước khi áp dụng, theo Điều 93 Bộ luật Lao động 2019.",
   "Đào tạo quản lý về cách giải thích hệ thống và trả lời câu hỏi của nhân viên.",
   "Trao đổi riêng với từng người về vị trí của họ trong hệ thống mới."]),
 ("Chạy thử và áp dụng", [
   "Chạy song song hoặc chạy thử ít nhất một kỳ lương, so sánh kết quả.",
   "Ghi nhận khiếu nại, thắc mắc và điều chỉnh những điểm bất hợp lý.",
   "Áp dụng chính thức, cập nhật hợp đồng lao động hoặc phụ lục khi có thay đổi lương.",
   "Lên lịch rà soát định kỳ (thường mỗi năm một lần)."]),
]
def _p3_tables():
    out = ""
    for gi, (g, items) in enumerate(P3_PHASES):
        body = "".join(f'<tr><td class="box"></td><td>{t}</td><td class="fill"></td><td style="width:6rem"></td></tr>' for t in items)
        out += f'<h3>Bước {gi + 1}. {g}</h3>' + _table(["Xong", "Việc cần làm", "Người phụ trách", "Hạn"], body)
    return out

DOC_3P = f'''
<h2>Trước khi bắt đầu</h2>
<p>Lương 3P trả lương theo 3 yếu tố: giá trị vị trí (P1), năng lực cá nhân (P2) và kết quả công việc (P3). Hệ thống chỉ bền khi 3 thứ nền tảng đã rõ: cơ cấu tổ chức, mô tả công việc và cách đo kết quả. Nếu chưa có, nên làm các phần đó trước.</p>
<p>Trả lời 3 câu hỏi sau trước khi khởi động:</p>
<ol>
  <li>Doanh nghiệp muốn giải quyết vấn đề gì bằng hệ thống lương mới? Ghi bằng một câu.</li>
  <li>Quỹ lương có thể tăng tối đa bao nhiêu phần trăm trong năm đầu?</li>
  <li>Ai là người quyết định cuối cùng khi có ý kiến trái chiều?</li>
</ol>

<h2>Danh sách việc theo bước</h2>
{_p3_tables()}

<h2>Rủi ro thường gặp</h2>
<ul class="doc-list">
  <li>Làm thang bảng lương trước khi chấm giá trị vị trí, dẫn tới khung lương theo cảm tính.</li>
  <li>Không mô phỏng chi phí, đến lúc áp dụng mới thấy quỹ lương vượt khả năng.</li>
  <li>Truyền thông muộn, nhân viên nghe tin đồn trước khi được giải thích.</li>
  <li>Chỉ số P3 không có nguồn số liệu tin cậy, cuối kỳ tranh cãi về cách tính.</li>
  <li>Không có cơ chế cho người đang hưởng cao hơn khung mới, gây mất người giỏi.</li>
</ul>
<p>Tài liệu này là danh sách việc để lập kế hoạch, không thay cho việc rà soát pháp lý. Thang bảng lương và quy chế cần đối chiếu với quy định lao động hiện hành tại thời điểm áp dụng.</p>
'''

# ---- 4. Bảng chấm điểm bài toán AI ----
AI_CRIT = [
 ("Tần suất lặp lại", "20%", "Vài lần mỗi năm.", "Hằng tuần.", "Nhiều lần mỗi ngày."),
 ("Thời gian đang tiêu tốn", "20%", "Dưới 2 giờ mỗi tháng cho cả bộ phận.", "Vài giờ mỗi tuần.", "Chiếm phần lớn thời gian của một hoặc nhiều người."),
 ("Mức chuẩn hóa của quy trình", "15%", "Mỗi người làm một kiểu, chưa có bước rõ.", "Có bước chung nhưng nhiều ngoại lệ.", "Có quy trình viết ra, đầu vào và đầu ra rõ."),
 ("Dữ liệu sẵn có", "15%", "Dữ liệu nằm rải rác, trên giấy hoặc trong đầu người làm.", "Có dữ liệu số nhưng chưa sạch, nhiều định dạng.", "Dữ liệu số, tập trung, có thể xuất ra được."),
 ("Mức an toàn khi AI sai", "15%", "Sai là thiệt hại lớn về tiền, pháp lý hoặc uy tín.", "Sai gây phiền nhưng sửa được.", "Có người kiểm trước khi dùng, sai dễ phát hiện."),
 ("Giá trị kinh doanh", "15%", "Chỉ tiện hơn một chút.", "Tiết kiệm chi phí hoặc tăng tốc độ rõ rệt.", "Ảnh hưởng trực tiếp tới doanh thu, khách hàng hoặc quyết định quản trị."),
]
DOC_AI = f'''
<h2>Cách dùng</h2>
<p>Bảng này giúp chọn bài toán AI đầu tiên đáng làm, thay vì bắt đầu từ công cụ. Liệt kê 3 đến 5 công việc ứng viên, chấm từng công việc theo 6 tiêu chí, nhân với trọng số rồi cộng lại. Bài toán điểm cao nhất, đồng thời có người chủ trì rõ, là ứng viên cho dự án thử.</p>

<h2>1. Tiêu chí chấm (thang 1 đến 5)</h2>
{_table(["Tiêu chí", "Trọng số", "1 điểm", "3 điểm", "5 điểm"], "".join(f'<tr><td><b>{t}</b></td><td>{w}</td><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for t, w, a, b, c in AI_CRIT))}
<p>Điểm 2 và 4 dùng khi thực tế nằm giữa 2 mô tả. Trọng số có thể điều chỉnh theo ưu tiên của doanh nghiệp, miễn tổng là 100%.</p>

<h2>2. Bảng chấm</h2>
{_table(["Bài toán ứng viên", "Tần suất", "Thời gian", "Chuẩn hóa", "Dữ liệu", "An toàn", "Giá trị", "Điểm có trọng số"], "".join('<tr><td class="fill" style="height:2.6rem"></td>' + '<td></td>' * 7 + '</tr>' for _ in range(5)))}
<p>Điểm có trọng số = Tần suất × 0,20 + Thời gian × 0,20 + Chuẩn hóa × 0,15 + Dữ liệu × 0,15 + An toàn × 0,15 + Giá trị × 0,15. Điểm tối đa là 5.</p>

<h2>3. Ví dụ minh họa</h2>
<p><em>Ví dụ dựng sẵn để hiểu cách chấm, không phải số liệu của doanh nghiệp nào.</em> Bài toán "Tổng hợp báo cáo bán hàng tuần từ file của các nhân viên kinh doanh": tần suất 4, thời gian 4, chuẩn hóa 3, dữ liệu 3, an toàn 4, giá trị 3. Điểm có trọng số = 0,8 + 0,8 + 0,45 + 0,45 + 0,6 + 0,45 = <b>3,55</b>.</p>

<h2>4. Điều kiện loại trước khi chấm</h2>
<p>Gạch bài toán khỏi danh sách nếu gặp một trong các trường hợp sau, dù điểm cao:</p>
<ul class="doc-list">
  <li>Dùng dữ liệu cá nhân hoặc dữ liệu mật mà doanh nghiệp chưa có quy định về việc đưa vào công cụ AI.</li>
  <li>Không có ai chịu trách nhiệm kiểm kết quả và chủ trì thay đổi cách làm.</li>
  <li>Quy trình đang sắp thay đổi lớn (đổi phần mềm, tái cấu trúc bộ phận).</li>
  <li>Kết quả sai có thể gây vi phạm pháp luật mà không có bước kiểm của con người.</li>
</ul>

<h2>5. Đọc kết quả</h2>
<div class="doc-score">
  <div><b>Từ 3,8 điểm</b><span>Ứng viên tốt cho dự án thử. Đặt mục tiêu đo được (giờ tiết kiệm, tỷ lệ lỗi) trước khi làm.</span></div>
  <div><b>2,8 – dưới 3,8</b><span>Có tiềm năng nhưng cần chuẩn hóa quy trình hoặc dữ liệu trước.</span></div>
  <div><b>Dưới 2,8</b><span>Chưa nên làm bằng AI lúc này; cải thiện cách làm thủ công hoặc chọn bài toán khác.</span></div>
</div>
<p>Các ngưỡng trên là gợi ý để thảo luận nội bộ, không phải chuẩn bắt buộc.</p>

<h2>6. Trước khi bắt tay vào dự án thử</h2>
{_table(["Câu hỏi", "Trả lời"], "".join(f'<tr><td>{t}</td><td class="fill" style="height:2.6rem"></td></tr>' for t in ["Người chủ trì phía nghiệp vụ là ai?", "Đo thành công bằng chỉ số nào, hiện đang là bao nhiêu?", "Dữ liệu nào được phép dùng, dữ liệu nào không?", "Ai kiểm kết quả của AI trước khi dùng?", "Sau bao lâu thì quyết định mở rộng hoặc dừng?"]))}
'''

DOCS = [
 ("checklist-he-thong-nhan-su", "Bảng kiểm", "30 tiêu chí trong 6 nhóm để chủ doanh nghiệp và người phụ trách nhân sự tự chấm hệ thống nhân sự đang vận hành, kèm cách đọc kết quả và thứ tự xử lý.",
  ["6 nhóm: cơ cấu, JD, mục tiêu, lương thưởng, tuyển dụng, đào tạo", "Thang chấm 0–1–2 theo thực tế vận hành", "Gợi ý thứ tự xử lý và bảng ghi chú hành động"],
  "Chủ doanh nghiệp, Giám đốc nhân sự", "20–30 phút", DOC_HR, "tvqt"),
 ("mau-mo-ta-cong-viec", "Biểu mẫu", "Mẫu JD nối trách nhiệm, chỉ số đo (KPI) và yêu cầu năng lực, để một bản JD dùng được cho cả tuyển dụng, đánh giá và đào tạo.",
  ["Bảng trách nhiệm kèm KPI và tỷ trọng", "Bảng quyền hạn và năng lực theo thang 1–5", "Ví dụ điền mẫu và các lỗi hay gặp"],
  "Quản lý trực tiếp, phụ trách nhân sự", "45–60 phút mỗi chức danh", DOC_JD, "tvqt"),
 ("checklist-trien-khai-luong-3p", "Bảng kiểm", "Danh sách việc theo 7 bước để chuẩn bị và triển khai lương 3P, từ thu thập dữ liệu đến chạy thử và áp dụng chính thức.",
  ["3 câu hỏi cần trả lời trước khi khởi động", "Việc theo bước, có cột người phụ trách và hạn", "Rủi ro thường gặp khi triển khai"],
  "Ban điều hành, nhóm dự án lương", "Dùng suốt dự án", DOC_3P, "tvqt"),
 ("bang-cham-diem-bai-toan-ai", "Công cụ", "Bảng chấm 6 tiêu chí có trọng số để chọn bài toán AI đầu tiên đáng làm, kèm điều kiện loại và câu hỏi trước dự án thử.",
  ["Mô tả mức 1, 3, 5 cho từng tiêu chí", "Bảng chấm 5 bài toán và công thức điểm", "Ví dụ minh họa và cách đọc kết quả"],
  "Chủ doanh nghiệp, trưởng bộ phận", "30 phút", DOC_AI, "ai"),
]
assert {d[0] for d in DOCS} == set(DOC_NAMES), "DOCS phải khớp DOC_NAMES trong dich_vu_con.py"

def doc_url(key):
    return f"{TN_PAGE}{key}/"

for key, typ, desc, _, who, time, content, _k in DOCS:
    name = DOC_NAMES[key]; path = doc_url(key)
    body = f'''
<main id="noi-dung" tabindex="-1">
<section class="section section--white"><div class="container doc-page">
  <nav class="breadcrumb doc-hide-print" aria-label="Đường dẫn"><ol><li><a href="/">Trang chủ</a></li><li><a href="{TN_PAGE}">Tài nguyên</a></li><li><span aria-current="page">{name}</span></li></ol></nav>
  <p class="eyebrow">{typ} · BGM</p>
  <h1>{name}</h1>
  <p class="lead">{desc}</p>
  <div class="doc-meta"><span><b>Dùng cho:</b> {who}</span><span><b>Thời gian:</b> {time}</span><span><b>Biên soạn:</b> BGM</span></div>
  <div class="doc-actions"><button type="button" class="btn btn--primary" data-print>{I["file"]} In hoặc lưu PDF</button><a class="btn btn--ghost" href="{TN_PAGE}">Các tài liệu khác</a></div>
  {content}
  <p class="doc-foot">Tài liệu của BGM, dùng nội bộ trong doanh nghiệp. Cần trao đổi thêm: hotline {PHONE}, email {EMAIL}.</p>
</div></section>
</main>
'''
    page(f"{name} | Tài nguyên BGM", desc, body, "", ("Đăng ký tư vấn", "#dang-ky"), "Liên hệ BGM", path=path,
         crumbs=[("Tài nguyên", TN_PAGE), (name, path)], noindex=True, sitemap=False)

# =====================================================================
# TRANG TÀI NGUYÊN
# =====================================================================
doc_cards = "".join(f'''<article class="doc-card" id="{key}" data-reveal style="--i:{i % 2}">
  <span class="doc-card__type">{I["file"]} {typ}</span>
  <h3>{DOC_NAMES[key]}</h3>
  <p>{desc}</p>
  <ul>{"".join(f"<li>{C}<span>{x}</span></li>" for x in bullets)}</ul>
  <p><b>Dùng cho:</b> {who}. <b>Thời gian:</b> {time}.</p>
  <a class="btn btn--primary" href="#dang-ky" data-doc="{key}">Nhận tài liệu {A}</a>
</article>''' for i, (key, typ, desc, bullets, who, time, _, _k) in enumerate(DOCS))

tn_body = f'''
<main id="noi-dung" tabindex="-1">
{page_hero("Tài nguyên", "Tài~liệu quản~trị dùng được ngay", "Bảng kiểm, biểu~mẫu và công~cụ BGM soạn để doanh~nghiệp tự rà~soát và bắt~đầu chuẩn~hóa. Mỗi tài~liệu có thể in hoặc lưu thành PDF.", "Nhận tài liệu", [("tai-lieu", "Danh sách tài liệu"), ("dang-ky", "Nhận tài liệu")])}

<section class="section section--white" id="tai-lieu" aria-labelledby="tl-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Danh sách tài liệu</p><h2 id="tl-title">4 tài~liệu để bắt~đầu</h2><p class="lead">Chọn tài liệu, điền thông tin ở biểu mẫu bên dưới. Tài liệu mở ngay sau khi gửi thành công.</p></div>
  <div class="docs">{doc_cards}</div>
</div></section>

{consult("khac", "Nhận tài~liệu", "Chọn tài liệu cần nhận và điền thông tin. Sau khi gửi, trang tài liệu mở ra để anh/chị đọc, in hoặc lưu thành PDF.", variant="resource", docs=[(k, DOC_NAMES[k], doc_url(k)) for k, *_ in DOCS])}
</main>
'''
page("Tài nguyên quản trị: bảng kiểm, biểu mẫu, công cụ | BGM",
     "Bảng kiểm hệ thống nhân sự, mẫu mô tả công việc gắn KPI và năng lực, checklist triển khai lương 3P, bảng chấm điểm bài toán AI. In hoặc lưu PDF.",
     tn_body, "", ("Nhận tài liệu", "#dang-ky"), "Nhận tài liệu", path=TN_PAGE, crumbs=[("Tài nguyên", TN_PAGE)])
