# Các phần dùng chung của web thật bgm.com.vn: cấu hình, <head>, header, menu mobile, footer, thanh CTA, form.
# Dựng từ mockup bản 4 (CEO duyệt 17/12/2026). Sửa cấu hình ở mục CẤU HÌNH rồi chạy: python _src/build.py
import base64, hashlib, json, re

# =============================================================================================
# CẤU HÌNH
# =============================================================================================
SITE = "https://bgm.com.vn"
# LAUNCH = False: web đang chạy thử → chặn công cụ tìm kiếm (meta noindex + robots.txt Disallow).
# Ngày ra mắt (đã có tên miền, CEO duyệt): đặt True rồi build lại.
LAUNCH = False
# Chỉ đặt True khi CEO cung cấp số, ngày, nơi cấp Giấy phép hoạt động dịch vụ việc làm
# (Luật Việc làm 74/2025/QH15, Nghị định 352/2025/NĐ-CP). False = ẩn mọi chỗ của lĩnh vực Tuyển dụng cấp cao.
RECRUIT_LICENSED = True  # CEO quyết 17/12/2026: hiện Tuyển dụng nhân sự cấp cao (CEO xác định không cung ứng/cho thuê lại lao động)
LICENSE_TEXT = ""  # ví dụ "Giấy phép hoạt động dịch vụ việc làm số …, cấp ngày …, nơi cấp …"
# Tin tức: bật khi có bài đầu tiên được duyệt.
SHOW_NEWS = False
# Góc quản trị (blog): bài viết đặt ở _src/goc-quan-tri/*.md, hướng dẫn ở _src/goc-quan-tri/HUONG-DAN.md.
SHOW_BLOG = True
# Địa chỉ Web App của Google Apps Script (google-apps-script-bgm-leads.gs). Để trống = nút gửi mở email soạn sẵn.
FORM_ENDPOINT = "https://script.google.com/macros/s/AKfycbwYrL4wMA1SpMCtmHU4a7hspbnn-8Lar-ONPA84QPIS1WJ_D9LM1r8n2u1DxdQwvr6MbA/exec"
# Mã đo lường GA4 (dạng G-XXXXXXX). Để trống = không gắn Google Analytics.
GA_ID = ""

# Gói mở đầu "Khám sức khỏe doanh nghiệp". Chỉ ghi điều CEO đã xác nhận; ô để trống thì web không hiện dòng đó
# (thay bằng câu "BGM báo cụ thể khi trao đổi ban đầu").
KHAM_DURATION = "2 giờ."  # CEO chốt 18/12/2026; thời lượng, ví dụ "2 tuần"
KHAM_FORMAT = "Một buổi làm việc với Ban điều hành, kèm phiếu khám theo 5 trụ."  # CEO chốt 18/12/2026; hình thức, ví dụ "1 buổi phỏng vấn Ban điều hành tại doanh nghiệp, phiếu khám trực tuyến"
KHAM_PRICE = "Miễn phí."  # CEO chốt 18/12/2026; chi phí, ví dụ "Miễn phí cho doanh nghiệp đăng ký trong tháng" hoặc "... triệu đồng, khấu trừ khi ký hợp đồng tư vấn"
KHAM_FOR = "Chủ doanh nghiệp và Ban điều hành muốn biết doanh nghiệp nên bắt đầu từ đâu."
KHAM_STEPS = ["Phiếu khám theo 5 trụ.", "Phỏng vấn Ban điều hành.", "Chấm điểm từng trụ theo thang 1–5.", "Bản đồ ưu tiên: việc nào làm trước, việc nào để sau."]
KHAM_GETS = ["Điểm của doanh nghiệp ở từng trụ trong 5 trụ BGM-OS, theo thang 1–5.",
             "Bản đồ ưu tiên: việc nào làm trước, việc nào để sau, theo giai đoạn phát triển."]

PHONE = "098 342 3822"; TEL = "+84983423822"; ZALO = "https://zalo.me/0983423822"; EMAIL = "phumanhbgm@gmail.com"  # CEO đổi số 18/12/2026
ZALO_QR = "/assets/brand/zalo-qr.png"  # mã QR Zalo của số trên, lấy từ dự án ngophumanh.com (18/12/2026)
ORG_NAME = "BGM Management & AI Consulting"  # tên hiển thị (thương hiệu)
# Thông tin pháp lý (CEO cung cấp 17/12/2026, đối chiếu masothue.com)
LEGAL_NAME = "Công ty TNHH Nhân lực và Tư vấn Quản trị BGM Việt Nam"
INTL_NAME = "BGM Vietnam Human Resources and Management Consulting Company Limited"
ADDRESS = "Khu đô thị Việt Hưng, Phường Việt Hưng, Hà Nội"  # CEO chốt 17/12/2026; không ghi MST

SHOW_RECRUIT = RECRUIT_LICENSED
PENDING = ""
def pend(k): return ""
def todo(kind, text=""):
    """Bản thật không hiện nhãn chờ CEO. Danh sách việc còn chờ ở _review/KE-HOACH-DUNG-WEB.md."""
    return ""

# =============================================================================================
# ICON
# =============================================================================================
def svg(path, extra=""):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"%s>%s</svg>' % (extra, path))

I = {
 "phone": svg('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>'),
 "spark": svg('<path d="M12 3l1.8 4.9L19 9.7l-5.2 1.8L12 16.4l-1.8-4.9L5 9.7l5.2-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>'),
 "chat": svg('<path d="M21 11.5a8.4 8.4 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.4 8.4 0 0 1-3.8-.9L3 21l1.9-5.7a8.4 8.4 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.4 8.4 0 0 1 3.8-.9h.5a8.5 8.5 0 0 1 8 8v.5z"/>'),
 "mail": svg('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>'),
 "pin": svg('<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>'),
 "arrow": svg('<path d="M5 12h14M13 6l6 6-6 6"/>'),
 "check": svg('<path d="M20 6 9 17l-5-5"/>'),
 "menu": svg('<path d="M4 6h16M4 12h16M4 18h16"/>'),
 "x": svg('<path d="M18 6 6 18M6 6l12 12"/>'),
 "plus": svg('<path d="M12 5v14M5 12h14"/>'),
 "shield": svg('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>'),
 "pulse": svg('<path d="M3 12h4l2.5-6 4 12 2.5-6H21"/>'),
 "target": svg('<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>'),
 "ruler": svg('<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 5-6"/>'),
 "transfer": svg('<path d="M17 3l4 4-4 4"/><path d="M3 7h18"/><path d="M7 21l-4-4 4-4"/><path d="M21 17H3"/>'),
 "layers": svg('<path d="m12 2 10 5-10 5L2 7l10-5z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>'),
 "alert": svg('<circle cx="12" cy="12" r="10"/><path d="M12 8v4M12 16h.01"/>'),
 "user": svg('<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>'),
 "dot": svg('<circle cx="12" cy="12" r="3.5" fill="currentColor" stroke="none"/>'),
 "file": svg('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h6"/>'),
 "eye": svg('<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'),
}

# =============================================================================================
# TRANG VÀ MENU
# =============================================================================================
# 4 lĩnh vực (CEO chốt 14/12/2026): (khóa, tên đầy đủ, tên ngắn trên menu, đường dẫn)
FIELDS_ALL = [
 ("tvqt", "Tư vấn quản trị", "Tư vấn quản trị", "/tu-van-quan-tri/"),
 ("dt", "Đào tạo quản lý, lãnh đạo và AI", "Đào tạo", "/dao-tao/"),
 ("td", "Tuyển dụng nhân sự cấp cao", "Tuyển dụng cấp cao", "/tuyen-dung-cap-cao/"),
 ("ai", "Giải pháp AI", "Giải pháp AI", "/giai-phap-ai/"),
]
FIELDS = [f for f in FIELDS_ALL if f[0] != "td" or SHOW_RECRUIT]
OS_PAGE, GT_PAGE, TT_PAGE, CS_PAGE, THANKS = "/phuong-phap-bgm-os/", "/gioi-thieu/", "/tin-tuc/", "/chinh-sach-bao-mat/", "/cam-on/"
BLOG_PAGE = "/goc-quan-tri/"; BLOG_NAME = "Góc quản trị"
LH_PAGE, FAQ_PAGE, TN_PAGE = "/lien-he/", "/cau-hoi-thuong-gap/", "/tai-nguyen/"
# Trang con theo gói dịch vụ: lấy đúng các nhóm việc/chương trình đã liệt kê ở 4 trang lĩnh vực (không thêm gói mới).
# (đuôi đường dẫn, tên trên menu, một câu mô tả cho thẻ ở trang tổng quan)
SUBNAV = {
 "tvqt": [("chien-luoc-ke-hoach-nam", "Chiến lược và kế hoạch năm (AOP)", "Đưa định hướng của chủ doanh nghiệp thành mục tiêu, kế hoạch hành động và ngân sách cho cả năm."),
          ("bsc-kpi-okr", "Hệ thống mục tiêu BSC/KPI, OKR", "Phân bổ mục tiêu từ cấp doanh nghiệp xuống từng đơn vị, có chỉ số đo và nhịp theo dõi."),
          ("co-cau-to-chuc-phan-quyen", "Cơ cấu tổ chức và phân quyền", "Thiết kế mới hoặc tái cấu trúc bộ máy, chức năng nhiệm vụ, ma trận RACI và phân cấp phê duyệt."),
          ("luong-3p", "Lương 3P và đánh giá hiệu suất", "Trả lương theo vị trí, năng lực và kết quả, gắn với đánh giá hiệu suất cá nhân."),
          ("khung-nang-luc", "Khung năng lực, nhân tài và kế nhiệm", "Xác định năng lực cho từng vị trí, nhận diện nhân tài và chuẩn bị người kế nhiệm."),
          ("quy-trinh-van-hanh", "Quy trình và hiệu quả vận hành", "Chuẩn hóa quy trình, điểm bàn giao giữa các bộ phận và chỉ số vận hành.")],
 "dt":   [("quan-tri-dieu-hanh-cho-ceo", "Quản trị và điều hành doanh nghiệp dành cho CEO", "Thiết kế tổ chức, phân quyền và xây dựng đội ngũ kế cận."),
          ("nang-luc-quan-ly-cap-trung", "Năng lực quản lý cấp trung", "Giao việc, dẫn dắt đội ngũ và quản trị hiệu suất."),
          ("he-thong-quan-tri-nhan-su-sme", "Xây dựng hệ thống quản trị nhân sự cho SME", "Cơ cấu tổ chức, KPI và lương 3P."),
          ("ai-for-ceo", "AI For CEO", "Chiến lược ứng dụng AI và AI Agent cho doanh nghiệp SME."),
          ("ai-cho-nha-quan-ly", "AI cho nhà quản lý", "Giao việc và giám sát AI Agent trong phòng ban."),
          ("ai-hr-thuc-chien", "AI HR Thực chiến", "Xây dựng và vận hành đội AI Agent cho phòng nhân sự."),
          ("ai-cho-marketing", "AI cho Marketing", "Triển khai và tối ưu chiến dịch với AI Agent."),
          ("ai-cho-sales", "AI cho Sales", "Quản lý cơ hội bán hàng và chăm sóc khách hàng với AI Agent.")],
 "td":   [("quan-ly-cap-trung", "Tuyển quản lý cấp trung", "Trưởng, phó phòng, quản lý bộ phận cho đơn vị đang mở rộng hoặc cần thay người."),
          ("quan-ly-cap-cao", "Tuyển quản lý cấp cao và Ban điều hành", "Giám đốc khối, giám đốc chức năng, giám đốc chi nhánh và vị trí trong Ban giám đốc.")],
 "ai":   [("audit-lo-trinh-ai", "AI Business Audit và lộ trình", "Đánh giá mức sẵn sàng, chọn bài toán ưu tiên và lập lộ trình ứng dụng AI."),
          ("ai-agent-tu-dong-hoa", "AI Agent và tự động hóa", "Thiết kế AI Agent theo chức năng, tự động hóa việc lặp lại và kết nối với phần mềm đang dùng."),
          ("dashboard-kho-tri-thuc", "Dashboard và kho tri thức", "Dashboard quản trị từ dữ liệu sẵn có và kho tri thức nội bộ có phân quyền.")],
}
if not SHOW_RECRUIT: SUBNAV.pop("td")
FIELD_HREF = {k: h for k, _, _, h in FIELDS_ALL}
def sub_href(k, slug): return FIELD_HREF[k] + slug + "/"
NAV_LABEL = {"td": 'Tuyển dụng<span class="visually-hidden"> cấp cao</span>'}
NAV = [("Giới thiệu", GT_PAGE, "gt"), ("BGM-OS", OS_PAGE, "os")] + [(NAV_LABEL.get(k, short), href, k) for k, _, short, href in FIELDS] + \
      ([("Tin tức", TT_PAGE, "tt")] if SHOW_NEWS else []) + ([(BLOG_NAME, BLOG_PAGE, "gqt")] if SHOW_BLOG else []) + [("Liên hệ", "/lien-he/", "lh")]

BRAND = "/assets/brand/"
def brand(home="/", dark=False):
    f = "logo-ngang-trang" if dark else "logo-ngang"
    img = ('<img class="brand-logo" src="{b}{f}-320.png" srcset="{b}{f}-320.png 1x, {b}{f}-640.png 2x" '
           'width="169" height="48" alt="BGM — Management &amp; AI Consulting">').format(b=BRAND, f=f)
    return '<a class="brand" href="%s" aria-label="BGM — Trang chủ">%s</a>' % (home, img)

def header(current="", cta=("Đăng ký tư vấn", "#dang-ky"), path=""):
    def cur(k, h):
        if k != current: return ""
        return ' aria-current="page"' if (not path or path == h) else ' class="is-active"'
    chev = svg('<path d="m6 9 6 6 6-6"/>')
    sm = I["arrow"].replace('<svg', '<svg width="20" height="20"')
    items = mitems = ""
    for t, h, k in NAV:
        subs = SUBNAV.get(k)
        name = re.sub(r"<[^>]+>", "", t.replace('<span class="visually-hidden">', " ")).strip()
        if not subs:
            items += '<li><a href="%s"%s>%s</a></li>' % (h, cur(k, h), t)
            mitems += '<li><a href="%s"%s><span class="mm__t">%s</span>%s</a></li>' % (
                h, cur(k, h), t, '<span class="mm__here">Đang xem</span>' if k == current and (not path or path == h) else sm)
            continue
        ac = lambda u: ' aria-current="page"' if u == path else ""
        links = '<li><a href="%s"%s><b>Tổng quan %s</b></a></li>' % (h, ac(h), name) + "".join(
            '<li><a href="%s"%s>%s</a></li>' % (sub_href(k, sl), ac(sub_href(k, sl)), lb) for sl, lb, _ in subs)
        items += ('<li class="has-sub"><a href="%s"%s>%s</a><button class="nav__toggle" type="button" aria-expanded="false" aria-controls="nav-sub-%s">'
                  '%s<span class="visually-hidden">Danh mục %s</span></button><div class="nav__sub" id="nav-sub-%s"><ul>%s</ul></div></li>') % (
                  h, cur(k, h), t, k, chev, name, k, links)
        opened = k == current
        mitems += ('<li class="mm__parent"><div class="mm__row"><a href="%s"%s><span class="mm__t">%s</span></a>'
                   '<button class="mm__toggle" type="button" aria-expanded="%s" aria-controls="mm-sub-%s">%s<span class="visually-hidden">Danh mục %s</span></button></div>'
                   '<ul class="mm__sub" id="mm-sub-%s"%s>%s</ul></li>') % (
                   h, cur(k, h), t, "true" if opened else "false", k, chev, name, k, "" if opened else " hidden", links)
    return f'''<a class="skip-link" href="#noi-dung">Bỏ qua tới nội dung</a>
<aside class="topbar on-dark" aria-label="Thông báo"><div class="container">
  <p class="topbar__offer"><i aria-hidden="true"></i><b>Khám sức khỏe doanh nghiệp miễn phí</b><span class="topbar__sub"> · 2 giờ cùng Ban điều hành, biết nên bắt đầu từ đâu</span>
    <a href="{OS_PAGE}#kham">Tìm hiểu {I["arrow"]}</a></p>
  <a class="topbar__mail" href="mailto:{EMAIL}">{I["mail"]} {EMAIL}</a>
</div></aside>
<div class="float-contact" aria-label="Liên hệ nhanh" role="group">
  <a class="float-contact__btn float-contact__btn--zalo" href="{ZALO}" target="_blank" rel="noopener" aria-label="Nhắn Zalo cho BGM: {PHONE}"><span class="float-contact__zalo" aria-hidden="true">Zalo</span><span class="float-contact__tip" aria-hidden="true">Nhắn Zalo</span></a>
  <a class="float-contact__btn float-contact__btn--call" href="tel:{TEL}" aria-label="Gọi hotline BGM: {PHONE}">{I["phone"]}<span class="float-contact__tip" aria-hidden="true">{PHONE}</span></a>
</div>
<header class="site-header" id="site-header"><div class="container">
  {brand()}
  <nav class="nav" aria-label="Menu chính"><ul>{items}</ul></nav>
  <div class="header-actions">
    <a class="btn btn--primary" href="{cta[1]}">{cta[0]}</a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu" data-menu-open>{I["menu"]}<span>Menu</span></button>
  </div>
  <span class="progress" aria-hidden="true"></span>
</div></header>
<div class="mobile-menu on-dark" id="mobile-menu" role="dialog" aria-modal="true" aria-label="Menu" hidden>
  <div class="mobile-menu__top">{brand(dark=True)}<button class="menu-toggle" type="button" data-menu-close aria-label="Đóng menu">{I["x"]}</button></div>
  <nav aria-label="Menu chính (điện thoại)"><ul>{mitems}</ul></nav>
  <div class="mobile-menu__cta"><a class="btn btn--primary btn--block" href="{cta[1]}" data-menu-close>{cta[0]}</a>
  <a class="btn btn--ghost btn--block" href="{ZALO}" target="_blank" rel="noopener">{I["chat"]} Nhắn Zalo</a></div>
  <div class="mobile-menu__contact"><span>Hotline: {PHONE}</span><span>Email: {EMAIL}</span></div>
</div>'''

def cta_bar(label="Đăng ký tư vấn", href="#dang-ky"):
    return f'''<nav class="cta-bar" aria-label="Liên hệ nhanh">
  <a href="tel:{TEL}">{I["phone"]}Gọi</a>
  <a href="{ZALO}" target="_blank" rel="noopener">{I["chat"]}Zalo</a>
  <a class="cta-bar__main" href="{href}">{label}</a>
</nav>'''

# =============================================================================================
# FORM ĐĂNG KÝ
# =============================================================================================
ERR = I["alert"].replace('<svg', '<svg width="16" height="16"')
def _field(fid, name, label, req=False, typ="text", ac="", full=False, err="", extra=""):
    star = ' <span class="req" aria-hidden="true">*</span>' if req else ' <span class="hint">(không bắt buộc)</span>'
    r = ' required aria-describedby="e-%s"' % fid if req else ""
    e = '<p class="field__error" id="e-%s">%s%s</p>' % (fid, ERR, err) if req else ""
    return '<div class="field%s"><label for="f-%s">%s%s</label><input id="f-%s" name="%s" type="%s" maxlength="120"%s%s%s>%s</div>' % (
        " full" if full else "", fid, label, star, fid, name, typ, ' autocomplete="%s"' % ac if ac else "", r, extra, e)

def consult(preselect="tvqt", heading="Trao~đổi về bài~toán của doanh~nghiệp",
            sub="Anh/chị mô tả ngắn vấn đề doanh nghiệp đang gặp. BGM sẽ liên hệ để trao đổi và đề xuất hướng giải quyết phù hợp với nguồn lực.", variant="consult",
            btn=None, eyebrow=None, docs=None):
    consent = f'''<div class="field full"><label class="consent"><input type="checkbox" name="consent" value="co" required aria-describedby="e-consent"><span>Tôi đồng ý để BGM dùng thông tin trên để liên hệ, theo <a href="{CS_PAGE}">Chính sách bảo mật</a>. <span class="req" aria-hidden="true">*</span></span></label><p class="field__error" id="e-consent">{ERR}Vui lòng tích ô đồng ý để gửi.</p></div>'''
    name = _field("name", "name", "Họ và tên", True, ac="name", err="Vui lòng nhập họ tên.")
    phone = _field("phone", "phone", "Số điện thoại / Zalo", True, "tel", "tel", err="Số điện thoại gồm 10 chữ số, ví dụ 0912 345 678.", extra=' inputmode="tel"')
    email = _field("email", "email", "Email", typ="email", ac="email")
    if variant == "recruit":
        title, btn = "Yêu cầu tuyển dụng", btn or "Gửi yêu cầu"
        levels = "".join('<option>%s</option>' % x for x in ["Quản lý cấp trung", "Quản lý cấp cao", "Ban điều hành"])
        fields = name + _field("role", "role", "Chức danh", ac="organization-title") + \
                 _field("company", "company", "Công ty", True, ac="organization", err="Vui lòng nhập tên công ty.") + phone + email + \
                 _field("position", "position", "Vị trí cần tuyển", True, err="Vui lòng cho biết vị trí cần tuyển, ví dụ Giám đốc kinh doanh.") + \
                 f'<div class="field"><label for="f-level">Cấp bậc <span class="hint">(không bắt buộc)</span></label><select id="f-level" name="level"><option value="">Chọn cấp bậc</option>{levels}</select></div>' + \
                 _field("place", "place", "Địa điểm làm việc") + _field("when", "when", "Thời điểm cần người", full=True) + \
                 '<div class="field full"><label for="f-msg">Mô tả ngắn <span class="hint">(không bắt buộc)</span></label><textarea id="f-msg" name="message" maxlength="1500" placeholder="Ví dụ: quy mô phòng, người báo cáo trực tiếp, lý do tuyển"></textarea></div>' + \
                 '<div class="field full"><label class="consent"><input type="checkbox" name="confidential" value="co"><span>Đây là vị trí tuyển kín.</span></label></div>'
        sideline = "Thông tin vị trí tuyển dụng được bảo mật, kể cả vị trí tuyển kín."
    elif variant == "resource":
        title, btn = "Thông tin nhận tài liệu", btn or "Nhận tài liệu"
        opts = "".join('<option value="%s" data-url="%s">%s</option>' % (k, u, n) for k, n, u in (docs or []))
        sizes = "".join('<option>%s</option>' % x for x in ["Dưới 20 người", "20–100 người", "100–300 người", "Trên 300 người"])
        fields = f'<div class="field full"><label for="f-doc">Tài liệu cần nhận <span class="req" aria-hidden="true">*</span></label><select id="f-doc" name="tai_lieu" required aria-describedby="e-doc"><option value="">Chọn tài liệu</option>{opts}</select><p class="field__error" id="e-doc">{ERR}Vui lòng chọn tài liệu.</p></div>' + \
                 name + _field("role", "role", "Chức danh", ac="organization-title") + _field("company", "company", "Công ty", ac="organization") + \
                 f'<div class="field"><label for="f-size">Quy mô nhân sự <span class="hint">(không bắt buộc)</span></label><select id="f-size" name="size"><option value="">Chọn quy mô</option>{sizes}</select></div>' + \
                 phone + email
        sideline = "Tài liệu mở ngay sau khi thông tin được gửi thành công; anh/chị có thể in hoặc lưu thành PDF."
    else:
        title, btn = "Thông tin liên hệ", btn or "Gửi đăng ký"
        opts = [("kham", "Khám sức khỏe doanh nghiệp")] + [(k, short) for k, _, short, _ in FIELDS] + [("khac", "Chưa rõ, cần tư vấn")]
        chips = "".join('<label><input type="radio" name="mang" value="%s"%s><span>%s</span></label>' % (v, " checked" if v == preselect else "", t) for v, t in opts)
        sizes = "".join('<option>%s</option>' % x for x in ["Dưới 20 người", "20–100 người", "100–300 người", "Trên 300 người"])
        fields = name + _field("role", "role", "Chức danh", ac="organization-title") + _field("company", "company", "Công ty", ac="organization") + \
                 f'<div class="field"><label for="f-size">Quy mô nhân sự <span class="hint">(không bắt buộc)</span></label><select id="f-size" name="size"><option value="">Chọn quy mô</option>{sizes}</select></div>' + \
                 phone + email + \
                 f'<fieldset class="field full chips-wrap" style="border:0;padding:0;margin:0"><legend>Lĩnh vực quan tâm</legend><div class="chips">{chips}</div></fieldset>' + \
                 '<div class="field full"><label for="f-msg">Nội dung ngắn <span class="hint">(không bắt buộc)</span></label><textarea id="f-msg" name="message" maxlength="1500" placeholder="Ví dụ: mở chi nhánh thứ ba, quản lý chưa theo kịp, cần phân quyền lại"></textarea></div>'
        sideline = "Khi đăng ký, doanh nghiệp không cần gửi tài liệu nội bộ."
    return f'''<section class="section section--navy on-dark" id="dang-ky" aria-labelledby="dk-title"><div class="container consult">
  <div class="consult__aside" data-reveal>
    <p class="eyebrow">{eyebrow or {"recruit": "Gửi yêu cầu tuyển dụng", "resource": "Nhận tài liệu"}.get(variant, "Đăng ký tư vấn")}</p>
    <h2 id="dk-title">{heading}</h2>
    <p class="lead">{sub}</p>
    <ul class="consult__list">
      <li>{I["check"]}<span>{"BGM có thể liên hệ để hỏi anh/chị cần hỗ trợ gì thêm; anh/chị không có nghĩa vụ sử dụng dịch vụ." if variant == "resource" else "BGM trao đổi để hiểu nhu cầu trước khi đề xuất phạm vi và báo giá."}</span></li>
      <li>{I["check"]}<span>{sideline}</span></li>
      <li>{I["check"]}<span>Thông tin đăng ký được xử lý theo <a href="{CS_PAGE}">Chính sách bảo mật</a>.</span></li>
    </ul>
    <div class="contact-lines">
      <a href="{ZALO}" target="_blank" rel="noopener">{I["chat"]} Nhắn Zalo: {PHONE}</a>
      <a href="tel:{TEL}">{I["phone"]} Gọi hotline: {PHONE}</a>
      <a href="mailto:{EMAIL}">{I["mail"]} Email: {EMAIL}</a>
    </div>
    <figure class="zalo-qr"><img src="{ZALO_QR}" width="485" height="480" alt="Mã QR Zalo số {PHONE}" loading="lazy"><figcaption>Quét mã bằng Zalo để nhắn BGM.</figcaption></figure>
  </div>
  <form class="form-card" novalidate data-reveal style="--i:1" aria-labelledby="form-title" data-lead-form data-kind="{variant}" data-thanks="{THANKS}">
    <h3 id="form-title">{title}</h3>
    <p>Mục có dấu <span class="req" aria-hidden="true">*</span> là bắt buộc.</p>
    <div class="form-grid">{fields}
      <div class="hp" aria-hidden="true"><label for="f-website">Website</label><input id="f-website" type="text" name="website" tabindex="-1" autocomplete="off"></div>
      {consent}
    </div>
    <div class="form-foot"><button class="btn btn--primary btn--block btn--wrap" type="submit">{btn} {I["arrow"]}</button>
    <small>Vui lòng không gửi dữ liệu nội bộ hoặc thông tin nhạy cảm qua biểu mẫu.</small>
    <small role="status" aria-live="polite" data-status></small></div>
    <noscript><p class="form-alt__note">Trình duyệt đang tắt JavaScript nên biểu mẫu chưa gửi được. Anh/chị vui lòng nhắn Zalo hoặc gọi {PHONE}, hoặc email {EMAIL}.</p></noscript>
    <div class="form-alt" data-alt data-phone="{PHONE}" hidden tabindex="-1" aria-labelledby="alt-title">
      <p class="form-alt__title" id="alt-title" data-alt-title>Gửi thông tin cho BGM qua kênh khác</p>
      <p class="form-alt__msg" data-alt-msg></p>
      <div class="form-alt__actions">
        <button class="btn btn--primary btn--wrap" type="button" data-copy>Sao chép thông tin đã điền</button>
        <a class="btn btn--ghost btn--wrap" href="{ZALO}" target="_blank" rel="noopener">{I["chat"]} Nhắn Zalo {PHONE}</a>
        <a class="btn btn--ghost btn--wrap" href="tel:{TEL}">{I["phone"]} Gọi {PHONE}</a>
        <a class="btn btn--ghost btn--wrap" href="mailto:{EMAIL}" data-mailto>{I["mail"]} Gửi email</a>
      </div>
      <small class="form-alt__copied" role="status" aria-live="polite" data-copy-status></small>
    </div>
  </form>
</div></section>'''

def kham_offer(cta_href="#dang-ky", more_href=None, heading_tag="h3"):
    """Thẻ "gói mở đầu" Khám sức khỏe doanh nghiệp: dành cho ai, thời lượng, hình thức, chi phí, khách nhận gì.
    Dòng nào CEO chưa xác nhận (ô cấu hình trống) thì không hiện."""
    rows = [("Dành cho", KHAM_FOR)]
    if KHAM_DURATION: rows.append(("Thời lượng", KHAM_DURATION))
    if KHAM_FORMAT: rows.append(("Hình thức", KHAM_FORMAT))
    if KHAM_PRICE: rows.append(("Chi phí", KHAM_PRICE))
    missing = [t for t, v in [("thời lượng", KHAM_DURATION), ("hình thức", KHAM_FORMAT), ("chi phí", KHAM_PRICE)] if not v]
    if missing:
        rows.append(((", ".join(missing)).capitalize(), "BGM thống nhất với anh/chị khi hẹn lịch khám."))
    dl = "".join(f'<div><dt>{t}</dt><dd>{v}</dd></div>' for t, v in rows)
    gets = "".join(f'<li>{I["check"]}<span>{x}</span></li>' for x in KHAM_GETS)
    more = f'<a class="link-arrow" href="{more_href}">Xem cách khám {I["arrow"]}</a>' if more_href else ""
    return f'''<div class="offer">
  <div class="offer__head"><span class="offer__tag">Gói mở đầu · G0</span>
    <{heading_tag} class="offer__title">Khám sức~khỏe doanh~nghiệp</{heading_tag}></div>
  <dl class="offer__facts">{dl}</dl>
  <p class="offer__label">Doanh nghiệp nhận được</p>
  <ul class="offer__gets">{gets}</ul>
  <p class="offer__note">Khi đăng ký, doanh nghiệp không cần gửi tài liệu nội bộ.</p>
  <div class="offer__cta"><a class="btn btn--primary btn--wrap" href="{cta_href}" data-pick="kham">Đăng ký khám sức khỏe doanh nghiệp {I["arrow"]}</a>{more}</div>
</div>'''

def footer():
    fl = "".join('<li><a href="%s">%s</a></li>' % (href, full) for k, full, _, href in FIELDS)
    news = (f'<li><a href="{TT_PAGE}">Tin tức</a></li>' if SHOW_NEWS else "") + (f'<li><a href="{BLOG_PAGE}">{BLOG_NAME}</a></li>' if SHOW_BLOG else "")
    lic = f'<p class="footer-legal">{LICENSE_TEXT}</p>' if LICENSE_TEXT else ""
    return f'''<footer class="site-footer on-dark"><div class="container">
  <div class="footer-grid">
    <div>{brand(dark=True)}<p>Tư vấn quản trị, đào tạo quản lý – lãnh đạo – AI{", tuyển dụng nhân sự cấp cao" if SHOW_RECRUIT else ""} và giải pháp AI cho doanh nghiệp Việt Nam.</p>{lic}</div>
    <div><h2>Lĩnh vực</h2><ul>{fl}</ul></div>
    <div><h2>BGM</h2><ul><li><a href="{GT_PAGE}">Giới thiệu</a></li><li><a href="{OS_PAGE}">Phương pháp BGM-OS</a></li>{news}<li><a href="{FAQ_PAGE}">Câu hỏi thường gặp</a></li><li><a href="{TN_PAGE}">Tài nguyên</a></li><li><a href="{LH_PAGE}">Liên hệ</a></li><li><a href="{CS_PAGE}">Chính sách bảo mật</a></li></ul></div>
    <div><h2>Liên hệ</h2><ul class="footer-contact"><li><span class="footer-contact__k">Hotline:</span><a href="tel:{TEL}">{PHONE}</a></li><li><span class="footer-contact__k">Zalo:</span><a href="{ZALO}" target="_blank" rel="noopener">{PHONE}</a></li><li><span class="footer-contact__k">Email:</span><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><span class="footer-contact__k">Địa chỉ:</span><span class="footer-contact__v">{ADDRESS}</span></li></ul></div>
  </div>
  <p class="footer-company">{LEGAL_NAME}</p>
  <div class="footer-bottom"><span>© 2026 {ORG_NAME.replace("&", "&amp;")}</span><span>Hệ sinh thái: <a href="https://aibiz.com.vn" target="_blank" rel="noopener">aibiz.com.vn</a> · <a href="https://www.aihr.com.vn" target="_blank" rel="noopener">aihr.com.vn</a> · <a href="https://ngophumanh.com" target="_blank" rel="noopener">ngophumanh.com</a></span></div>
</div></footer>'''

# =============================================================================================
# <head>: SEO, chia sẻ mạng xã hội, chính sách nội dung (CSP)
# =============================================================================================
JS_FLAG = "document.documentElement.classList.add('js')"
JS_FLAG_HASH = "sha256-" + base64.b64encode(hashlib.sha256(JS_FLAG.encode()).digest()).decode()

def csp():
    script = ["'self'", "'%s'" % JS_FLAG_HASH]
    connect = ["'self'", "https://script.google.com", "https://script.googleusercontent.com"]
    img = ["'self'", "data:"]
    if GA_ID:
        script.append("https://www.googletagmanager.com")
        connect += ["https://*.google-analytics.com", "https://*.analytics.google.com", "https://www.googletagmanager.com"]
        img += ["https://*.google-analytics.com", "https://www.googletagmanager.com"]
    return ("default-src 'self'; script-src %s; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
            "font-src https://fonts.gstatic.com; img-src %s; connect-src %s; frame-src https://www.google.com; base-uri 'self'; form-action 'self'; "
            "object-src 'none'; upgrade-insecure-requests") % (" ".join(script), " ".join(img), " ".join(connect))

ORG_LD = {
    "@type": "ProfessionalService", "@id": SITE + "/#org", "name": ORG_NAME, "alternateName": ["BGM", "Business Growth Management"], "legalName": LEGAL_NAME,
    "url": SITE + "/", "logo": SITE + "/assets/brand/icon-512.png", "image": SITE + "/assets/brand/og-image-1200x630.png",
    "email": EMAIL, "telephone": TEL, "areaServed": "VN",
    "address": {"@type": "PostalAddress", "streetAddress": "Khu đô thị Việt Hưng, Phường Việt Hưng", "addressLocality": "Hà Nội", "addressCountry": "VN"},
    "description": "Tư vấn quản trị, đào tạo quản lý, lãnh đạo và AI, tuyển dụng nhân sự cấp cao và giải pháp AI cho doanh nghiệp Việt Nam, theo phương pháp BGM-OS.",
    "knowsAbout": ["Tư vấn quản trị doanh nghiệp", "Đào tạo quản lý và lãnh đạo", "Ứng dụng AI trong doanh nghiệp", "Tuyển dụng nhân sự cấp cao", "KPI, OKR, BSC", "Lương 3P"],
    "founder": {"@type": "Person", "name": "Ngô Phú Mạnh", "url": "https://ngophumanh.com", "jobTitle": "Chuyên gia Tư vấn Quản trị, AI Architect",
                "knowsAbout": ["Chiến lược nhân sự", "Tái cấu trúc tổ chức", "Lương 3P", "BSC/KPI", "OKR", "Khung năng lực", "Đào tạo và phát triển lãnh đạo, quản lý", "Tuyển dụng nhân sự cấp cao", "Văn hóa doanh nghiệp", "Quản trị thay đổi", "AI HR", "AI Automation", "AI Agent"]},
    "sameAs": ["https://aibiz.com.vn", "https://www.aihr.com.vn"],
}

def _plain(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s).replace("&amp;", "&").replace("&nbsp;", " ").replace("~", " ")).strip()

def head(title, desc, path, crumbs=None, faqs=None, noindex=False, css_ver="1", js_ver="1", ld=None, og_type="website", og_image=None, extra_meta=""):
    url = SITE + path
    robots = "noindex, nofollow" if (noindex or not LAUNCH) else "index, follow, max-image-preview:large"
    graph = []
    if path == "/":
        graph += [ORG_LD, {"@type": "WebSite", "@id": SITE + "/#web", "url": SITE + "/", "name": ORG_NAME, "inLanguage": "vi", "publisher": {"@id": SITE + "/#org"}}]
    if crumbs:
        items = [{"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": SITE + "/"}] + \
                [{"@type": "ListItem", "position": i + 2, "name": n, "item": SITE + p} for i, (n, p) in enumerate(crumbs)]
        graph.append({"@type": "BreadcrumbList", "itemListElement": items})
    svc = {href: name for _, name, _, href in FIELDS}.get(path)
    if svc:
        graph.append({"@type": "Service", "@id": url + "#dich-vu", "name": svc, "serviceType": svc, "url": url,
                      "description": _plain(desc), "areaServed": {"@type": "Country", "name": "Việt Nam"}, "inLanguage": "vi",
                      "provider": {"@type": "ProfessionalService", "@id": SITE + "/#org", "name": ORG_NAME, "url": SITE + "/"}})
    graph += ld or []
    if faqs:
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": _plain(q),
                      "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in faqs]})
    ld = ('<script type="application/ld+json">%s</script>\n' % json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)) if graph else ""
    ga = f' data-ga="{GA_ID}"' if GA_ID else ""
    return f'''<!DOCTYPE html>
<html lang="vi"{ga}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{csp()}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
{"" if path == "/404.html" else f'<link rel="canonical" href="{url}">'}
<meta name="theme-color" content="#0A2240">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="vi_VN">
<meta property="og:site_name" content="BGM">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{(og_image or (SITE + "/assets/brand/og-image-1200x630.png", 1200, 630))[0]}">
<meta property="og:image:width" content="{(og_image or ("", 1200, 630))[1]}">
<meta property="og:image:height" content="{(og_image or ("", 1200, 630))[2]}">
{extra_meta}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/brand/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/brand/icon-32.png">
<link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png">
{f'<link rel="alternate" type="application/rss+xml" title="{BLOG_NAME} – BGM" href="{BLOG_PAGE}rss.xml">' if SHOW_BLOG else ""}
<script>{JS_FLAG}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&amp;display=swap">
<link rel="stylesheet" href="/assets/css/bgm.css?v={css_ver}">
<script src="/assets/js/bgm.js?v={js_ver}" defer id="bgm-js" data-endpoint="{FORM_ENDPOINT}" data-email="{EMAIL}"></script>
{ld}</head>
<body>
'''
