# Sinh toàn bộ web thật bgm.com.vn. Chạy từ thư mục repo: python _src/build.py
# Dựng từ mockup bản 4 (CEO duyệt 17/12/2026). Lời văn theo bgm-website/_review/noi-dung/.
# Không bịa: BGM là công ty mới, chưa có khách hàng. Cấu hình (ra mắt, giấy phép, form, GA4) ở partials.py.
import os, sys, re, hashlib
sys.path.insert(0, os.path.dirname(__file__))
from partials import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
CSS = "".join(open(os.path.join(HERE, f), encoding="utf-8").read() for f in ("bgm.css", "bgm-them.css", "bgm-nang-cap.css"))
JSRC = open(os.path.join(HERE, "bgm.js"), encoding="utf-8").read()
CSS_V = hashlib.sha1(CSS.encode()).hexdigest()[:8]; JS_V = hashlib.sha1(JSRC.encode()).hexdigest()[:8]
PHOTO = "/assets/img/chan-dung-ngo-phu-manh.webp"  # ảnh minh họa AI mang hình ảnh anh Mạnh, anh tự tạo (880x1100)

def pic_img(name, alt, w, h, sizes, lazy=True, prio=False, extra=""):
    """Ảnh responsive: /assets/img/<name>-800.webp và -1600.webp. Ảnh minh họa tạo bằng AI (xem README, mục Nguồn ảnh)."""
    load = ' loading="lazy" decoding="async"' if lazy else (' fetchpriority="high"' if prio else "")
    return (f'<img src="/assets/img/{name}-1600.webp" srcset="/assets/img/{name}-800.webp 800w, /assets/img/{name}-1200.webp 1200w, /assets/img/{name}-1600.webp 1600w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"{load}{extra}>')

# Infographic: bản ngang cho máy tính, bản dọc (<tên>-doc-*.webp, rộng 1080) cho điện thoại. Số = chiều cao bản dọc.
INFOG_DOC = {"ai-agent-nguoi-duyet": 1928, "bgm-os-mo-hinh-v2": 2859, "ceo-chon-bai-toan-ai": 1838, "ceo-giam-phu-thuoc": 1808, "co-cau-raci-doa-v2": 2688, "hr-chia-viec-ai": 1932, "kho-tri-thuc": 1377, "khung-nang-luc-mo-hinh-v2": 1767, "kpi-phan-bo-v2": 2613, "lo-trinh-ai": 1715, "luong-3p-mo-hinh-v2": 1721, "marketing-phan-hoi-noi-dung": 1724, "nhan-su-vi-tri-mau": 1563, "ogsm-ke-hoach-v2": 1853, "quan-ly-giam-sat-agent": 1661, "quan-ly-muc-tieu-phong": 1352, "quy-trinh-chuan-v2": 2330, "sales-khong-bo-sot": 2007, "tuyen-dung-4-buoc": 1580, "tuyen-dung-6-buoc-v2": 2336}
def infog_pic(name, alt):
    img = pic_img(name, alt, 1600, 900, "(min-width:80em) 75rem, 100vw")
    if name not in INFOG_DOC: return img
    u = f"/assets/img/{name}-doc-"
    return (f'<picture><source media="(max-width:37.5em)" srcset="{u}720.webp 720w, {u}1080.webp 1080w" sizes="92vw" '
            f'width="1080" height="{INFOG_DOC[name]}" type="image/webp">{img}</picture>')

# Ảnh đầu trang con (ảnh minh họa) theo nhãn lĩnh vực
HERO_IMG = {"Tư vấn quản trị": "tu-van-quan-tri", "Đào tạo quản lý, lãnh đạo và AI": "dao-tao", "Tuyển dụng nhân sự cấp cao": "tuyen-dung-cap-cao",
            "Giải pháp AI": "giai-phap-ai", "Giới thiệu": "gioi-thieu-doi-ngu", "BGM-OS": "bgm-os"}
HERO_TOP = {"tu-van-quan-tri", "tu-van-ke-hoach", "tu-van-chi-so", "ai-trao-doi", "gioi-thieu-doi-ngu", "co-cau-to-chuc", "khung-nang-luc-hop", "quy-trinh-nha-may", "tuyen-dung-trao-doi", "tuyen-dung-bat-tay"}  # ảnh có đầu người sát mép trên: canh theo mép trên để không cắt đầu
# Ảnh đầu trang riêng cho một số trang con (ảnh CEO cung cấp 18/12/2026), để không lặp ảnh của trang mẹ
SUB_HERO = {"chien-luoc-ke-hoach-nam": "tu-van-ke-hoach", "bsc-kpi-okr": "tu-van-chi-so", "dashboard-kho-tri-thuc": "ai-mang-du-lieu",
            "co-cau-to-chuc-phan-quyen": "co-cau-to-chuc", "khung-nang-luc": "khung-nang-luc-hop", "quy-trinh-van-hanh": "quy-trinh-nha-may",
            "quan-ly-cap-trung": "tuyen-dung-trao-doi", "quan-ly-cap-cao": "tuyen-dung-bat-tay"}
def hero_bg(key, img=None):
    n = img or HERO_IMG.get(key)
    cls = "page-hero__bg page-hero__bg--top" if n in HERO_TOP else "page-hero__bg"
    return f'<figure class="{cls}" aria-hidden="true">{pic_img(n, "", 1600, 1067, "100vw", lazy=False, prio=True, extra=" data-parallax")}</figure>' if n else ""
# Số lĩnh vực đang hiện: 4 khi có giấy phép dịch vụ việc làm, 3 khi ẩn Tuyển dụng cấp cao.
N = "4" if SHOW_RECRUIT else "3"; NC = N  # CEO 18/12/2026: số đếm viết bằng chữ số, cả trong tiêu đề
NREST = "3" if SHOW_RECRUIT else "2"  # bộ chân dung của chuyên gia, CEO chốt 17/12/2026
A = I["arrow"]; C = I["check"]
NW = lambda t: '<span class="nw">%s</span>' % t

def li(items, icon=None):
    return "".join("<li>%s<span>%s</span></li>" % (icon or C, x) for x in items)
DOT = I["dot"]  # dấu trung tính cho danh sách "vấn đề/dấu hiệu" (dấu tích dễ hiểu nhầm là điều tốt)

def steps_html(steps):
    return "".join(f'<li class="step" data-reveal style="--i:{i}"><h3>{t}</h3><p>{b}</p></li>' for i, (t, b) in enumerate(steps))

def faq_html(faqs):
    return "".join(f'<details><summary>{q}{I["plus"]}</summary><p>{a}</p></details>' for q, a in faqs)

# Từ ghép 2 âm tiết hay gặp trong tiêu đề nhỏ (h3, h4, câu hỏi FAQ): gắn bằng khoảng trắng không ngắt
# để không bị tách giữa từ khi xuống dòng. Danh sách mở rộng khi có nội dung mới.
WORDS = """doanh nghiệp|vận hành|kinh doanh|quản trị|quản lý|hệ thống|nhân sự|tổ chức|phân quyền|lãnh đạo|chiến lược|mục tiêu|đào tạo|tuyển dụng|phỏng vấn|tự động|hiệu quả|kết quả|bàn giao|tài liệu|nội bộ|thế nào|cấp bậc|chương trình|đội ngũ|dữ liệu|thử nghiệm|giải pháp|lộ trình|ứng viên|ứng dụng|cấp cao|cấp trung|sức khỏe|năng lực|chuyên gia|sáng lập|nhân lực|phát triển|làn sóng|thách thức|tư duy|thay thế|kế hoạch|quy trình|mô hình|tập đoàn|đương nhiệm|danh sách|công cụ|câu hỏi|khách hàng|phòng ban|chăm sóc|bán hàng|giao việc|giám sát|hiệu suất|cơ cấu|tối ưu|chiến dịch|cơ hội|đầu tiên|thực tế|công việc|nền tảng|điều hành|trao đổi|dự án|phù hợp|bao lâu|kế cận|thực chiến|khai giảng|áp dụng|cam kết|con số|giống nhau|đăng ký|người dùng|ban đầu|chi phí|nhiều|kiểm soát|phối hợp|chức năng|nhiệm vụ|ra quyết định|đánh giá|hồ sơ|vị trí|chân dung|nhận việc|bảo mật|thông tin|phạm vi|vừa với|AI Agent|Phân quyền|Mục tiêu|Lãnh đạo|Vận hành|Nhân sự""".split("|")
import re as _re
_WRE = _re.compile("|".join(sorted((_re.escape(w) for w in WORDS if " " in w), key=len, reverse=True)), _re.I)
def _bind_text(t):
    return _WRE.sub(lambda m: m.group(0).replace(" ", "&nbsp;"), t)
def bind_small_headings(html):
    def fix(m):
        inner = _re.sub(r">([^<]+)<", lambda k: ">" + _bind_text(k.group(1)) + "<", ">" + m.group(3) + "<")[1:-1]
        return "<%s%s>%s</%s>" % (m.group(1), m.group(2), inner, m.group(1))
    return _re.sub(r"<(h3|h4|summary|th)([^>]*)>(.*?)</\1>", fix, html, flags=_re.S)

def relativize(html, path):
    """Đổi liên kết gốc "/x/" thành liên kết tương đối theo độ sâu của trang, để web chạy được
    ở cả bgm.com.vn lẫn địa chỉ xem thử (vd. phumanhai.github.io/bgm/)."""
    depth = path.strip("/").count("/") + 1 if path.strip("/") else 0
    if path.endswith(".html"): depth -= 1
    pre = "../" * depth
    def one(u):
        if not u.startswith("/") or u.startswith("//"): return u
        u = u[1:]
        if u == "" or u.startswith("#"): return (pre or "./") + u
        return pre + u
    html = re.sub(r'(\s(?:href|src|data-thanks|data-url))="([^"]*)"', lambda m: '%s="%s"' % (m.group(1), one(m.group(2))), html)
    html = re.sub(r'srcset="([^"]*)"', lambda m: 'srcset="%s"' % ", ".join(
        " ".join([one(part.split()[0])] + part.split()[1:]) for part in m.group(1).split(", ")), html)
    return html

def tidy(html):
    # Bỏ đoạn rỗng còn lại sau khi ẩn nhãn chờ CEO
    return re.sub(r'<p(?: class="[^"]*")?(?: style="[^"]*")?>\s*</p>\s*', "", html)

PAGES = []  # (đường dẫn, html, đưa vào sitemap?)
PAGE_META = {}  # đường dẫn → (title, mô tả), dùng cho llms.txt
LASTMOD = {}  # đường dẫn → ngày cập nhật (YYYY-MM-DD) cho sitemap; trang không có thì lấy ngày build
def page(title, desc, body, current="", cta=("Đăng ký tư vấn", "#dang-ky"), bar=None, path="/", crumbs=None, faqs=None, noindex=False, sitemap=True,
         ld=None, og_type="website", og_image=None, extra_meta="", lastmod=None):
    bar = bar or (cta[0] if len(cta[0]) <= 16 else "Gửi yêu cầu")
    # "~" trong tiêu đề = khoảng trắng không ngắt giữa các âm tiết của MỘT từ tiếng Việt (vd "doanh~nghiệp"),
    # để trình duyệt chỉ xuống dòng giữa các từ. Cụm ngắn nên không gây tràn ngang ở 320px.
    body = bind_small_headings(body.replace("~", "&nbsp;"))
    html = head(title, desc, path, crumbs, faqs, noindex, CSS_V, JS_V, ld, og_type, og_image, extra_meta) + header(current, cta, path) + body + footer() + cta_bar(bar, cta[1]) + "\n</body>\n</html>\n"
    html = relativize(tidy(html), path)
    PAGES.append((path, html, sitemap and not noindex)); PAGE_META[path] = (title, desc)
    if lastmod: LASTMOD[path] = lastmod
    return html

def page_hero(field_label, h1, lead, cta_label, toc_items, extra="", eyebrow=None, ghost=None, parent=None, img=None):
    """parent=(nhãn, đường dẫn) cho trang con: đường dẫn Trang chủ / Lĩnh vực / Gói; ảnh nền lấy theo lĩnh vực."""
    toc = "".join(f'<li><a href="#{a}"><b>{i+1:02d}</b>{t}</a></li>' for i, (a, t) in enumerate(toc_items))
    ghost = ghost or (ZALO, f'{I["chat"]} Nhắn Zalo', ' target="_blank" rel="noopener"')
    bg = hero_bg(parent[0] if parent else field_label, img)
    mid = f'<li><a href="{parent[1]}">{parent[0]}</a></li>' if parent else ""
    return f'''<section class="page-hero{" page-hero--img" if bg else ""}">{bg}<div class="container">
  <nav class="breadcrumb" aria-label="Đường dẫn"><ol><li><a href="/">Trang chủ</a></li>{mid}<li><span aria-current="page">{field_label}</span></li></ol></nav>
  <div class="page-hero__grid">
    <div>
      <p class="eyebrow" data-reveal>{eyebrow or field_label}</p>
      <h1 data-reveal style="--i:1">{h1}</h1>
      <p class="lead" data-reveal style="--i:2">{lead}</p>
      <div class="hero-actions" data-reveal style="--i:3"><a class="btn btn--primary btn--wrap" href="#dang-ky">{cta_label} {A}</a><a class="btn btn--ghost" href="{ghost[0]}"{ghost[2]}>{ghost[1]}</a></div>
      {extra}
    </div>
    <nav class="toc" aria-label="Trong trang này" data-reveal style="--i:2"><h2>Trong trang này</h2><ol>{toc}</ol></nav>
  </div>
</div></section>'''

def os_link(codes, text):
    """Dòng nối trang lĩnh vực với phương pháp BGM-OS (mã công cụ + câu + liên kết)."""
    chips = "".join(f"<li>{c}</li>" for c in codes)
    return f'''<aside class="os-link" data-reveal aria-label="Trong phương pháp BGM-OS">
  <ul class="os-link__codes" aria-label="Công cụ BGM-OS">{chips}</ul>
  <p><strong>Trong phương pháp BGM-OS:</strong> {text}</p>
  <a class="link-arrow" href="{OS_PAGE}">Tìm hiểu BGM-OS {A}</a>
</aside>'''

def pkg_section(k, h2, lead):
    """Khối "Các gói dịch vụ" ở trang lĩnh vực: thẻ dẫn vào từng trang con (SUBNAV trong partials.py)."""
    subs = SUBNAV.get(k, [])
    cards = "".join(f'<a class="pkg" href="{sub_href(k, sl)}" data-reveal style="--i:{i % 3}"><span class="pkg__no">{i+1:02d}</span><h3>{lb}</h3><p>{d}</p><span class="link-arrow">Xem chi tiết {A}</span></a>' for i, (sl, lb, d) in enumerate(subs))
    return f'''<section class="section" id="goi-dich-vu" aria-labelledby="goi-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Các gói dịch vụ</p><h2 id="goi-title">{h2}</h2><p class="lead">{lead}</p></div>
  <div class="pkgs{" pkgs--3" if len(subs) % 3 == 0 else ""}">{cards}</div>
</div></section>'''

def sub_links(k, slugs):
    names = {sl: lb for sl, lb, _ in SUBNAV.get(k, [])}
    return "".join(f'<a class="link-arrow" href="{sub_href(k, sl)}">{names[sl]} {A}</a>' for sl in slugs if sl in names)

def founder_exp(title=True, intro="18 năm ở các vị trí quản lý tại doanh nghiệp, tập đoàn đa ngành quy mô từ 500 đến 24.000 nhân sự."):
    t = '<div class="exp__title"><h3>Kinh nghiệm của chuyên gia sáng lập</h3></div>' if title else ""
    # Theo lời CEO 18/12/2026: chỉ ghi vai trò, tên tập đoàn và lĩnh vực kinh doanh (lấy từ ngophumanh.com/gioi-thieu); không mô tả việc làm ở từng nơi, không gán vai trò cho từng công ty.
    return f'''<div class="exp">
  {t}
  <p class="exp__intro">{intro}</p>
  <p class="exp__roles"><strong>Vai trò đã đảm nhiệm:</strong> Quản lý Đào tạo, Giám đốc Nhân sự, Giám đốc Vận hành.</p>
  <p class="exp__roles"><strong>Hoạt động hiệp hội:</strong> Nguyên Trưởng ban Đào tạo và Phát triển, Ban Thu hút và Tuyển dụng nhân tài - Hiệp hội nhân sự HRA.</p>
  <p class="exp__roles"><strong>Dự án chuyển đổi số:</strong> Tham gia triển khai các dự án chuyển đổi số quản trị nhân sự (HRM) và ERP SAP S/4HANA.</p>
  <p class="exp__label">Các tập đoàn đã làm việc và lĩnh vực kinh doanh</p>
  <dl>
    <div><dt>IT Japan Academy</dt><dd>Công nghệ thông tin, đào tạo.</dd></div>
    <div><dt>Trí Việt</dt><dd>Tài chính, chứng khoán.</dd></div>
    <div><dt>Thaco - Trường Hải</dt><dd>Sản xuất, kinh doanh và phân phối ô tô.</dd></div>
    <div><dt>Eurowindow</dt><dd>Sản xuất, thi công hệ thống cửa và vách kính, bất động sản, trung tâm thương mại.</dd></div>
    <div><dt>Mavin Group</dt><dd>Thức ăn chăn nuôi, chăn nuôi, thực phẩm, dược thú y.</dd></div>
    <div><dt>Vinphaco</dt><dd>Sản xuất, phân phối dược phẩm kênh ETC, OTC và xuất khẩu.</dd></div>
    <div><dt>A&amp;T Group</dt><dd>Chủ đầu tư Bất động sản, Dịch vụ phi hàng không, Quản lý và vận hành bất động sản.</dd></div>
  </dl>
</div>'''
FOUNDER_EXP = founder_exp()

# =====================================================================
# BGM-OS — dữ liệu dùng chung cho trang chủ và trang Phương pháp
# (_review/BGM-OS-ban-nhap-1.md bản 2, CEO duyệt 5 trụ + 10 công cụ 14/12/2026)
# =====================================================================
PILLARS = [  # (chữ, tên trụ, mô tả ngắn trang chủ, mã công cụ)
 ("S", "Chiến~lược &amp; Mục~tiêu", "Mục tiêu, kế hoạch năm, hệ thống chỉ tiêu.", ["G1", "G2"]),
 ("O", "Tổ~chức &amp; Phân~quyền", "Cơ cấu, chức năng nhiệm vụ, quyền ra quyết định.", ["G3", "G4"]),
 ("P", "Con~người &amp; Lãnh~đạo", "Năng lực, đãi ngộ, đội ngũ quản lý và kế cận.", ["G5", "G6", "G7"]),
 ("R", "Quy~trình &amp; Vận~hành", "Quy trình, phối hợp, kiểm soát.", ["G8"]),
 ("A", "Dữ~liệu &amp; AI", "Báo cáo quản trị, AI Agent, quy định dùng AI.", ["G9", "G10"]),
]
STAGES = ["Khởi lập", "Tăng tốc", "Mở rộng", "Hệ thống hóa"]

def osmap(with_codes=False, caption="", g0="h3"):
    """Sơ đồ G0 → 5 trụ, dựng bằng HTML/CSS (không ảnh). Đường nối là trang trí; nội dung đọc theo thứ tự DOM."""
    items = ""
    for i, (L, name, desc, codes) in enumerate(PILLARS):
        node = '<i class="osmap__node" aria-hidden="true"></i>' if L == "A" else ""
        cs = f'<ul class="osmap__codes" aria-label="Công cụ">{"".join(f"<li>{c}</li>" for c in codes)}</ul>' if with_codes else ""
        items += f'''<li class="osmap__pillar" style="--i:{i}">
      <span class="osmap__letter" aria-hidden="true">{L}{node}</span>
      <div><h3><span class="visually-hidden">{L} · </span>{name}</h3><p>{desc}</p>{cs}</div>
    </li>'''
    cap = f'<figcaption class="osmap__cap">{caption}</figcaption>' if caption else ""
    return f'''<figure class="osmap" data-reveal aria-label="Cấu trúc BGM-OS: bước khám G0 và 5 trụ">
  <div class="osmap__g0">
    <span class="osmap__code">G0</span>
    <div><{g0} class="osmap__g0t">Khám sức~khỏe doanh~nghiệp</{g0}><p>Đánh giá doanh nghiệp theo 5 trụ, chấm điểm và lập bản đồ ưu tiên: việc nào làm trước, việc nào để sau.</p></div>
  </div>
  <ol class="osmap__pillars" aria-label="5 trụ nền tảng, theo thứ tự xây dựng">{items}</ol>
  {cap}
</figure>'''

def osroute():
    st = "".join(f'<li style="--i:{i}"><span>{s}</span></li>' for i, s in enumerate(STAGES))
    return f'''<div class="osroute" aria-hidden="true">
  <ol class="osroute__stages">{st}</ol>
  <div class="osroute__ai"><b>AI</b><i></i></div>
</div>'''

# =====================================================================
# TRANG CHỦ (noi-dung/trang-chu.md bản 3)
# =====================================================================
FLAG_TD = PENDING
fields_home = [  # (tên, phụ, trang, vấn đề [Phần 2], mô tả [Phần 3], ý chính, liên kết, nhãn)
 ("Tư vấn quản trị", "", "/tu-van-quan-tri/", "Kế hoạch chưa chuyển thành kết quả",
  "Chẩn đoán đúng vấn đề từ góc nhìn toàn doanh nghiệp, rồi thiết kế cơ cấu, phân quyền, quy trình và KPI vừa với nguồn lực.",
  ["Chiến lược, kế hoạch kinh doanh năm (AOP)", "Cơ cấu tổ chức, phân quyền, quy trình", "BSC/KPI, OKR, hệ thống nhân sự và lương 3P"], "Xem Tư vấn quản trị", ""),
 ("Đào tạo", "Quản lý, lãnh đạo và AI", "/dao-tao/", "Đội ngũ quản lý thiếu công cụ điều hành",
  "Chương trình in-house thiết kế từ nhu cầu thực tế của doanh nghiệp, gắn với công việc hằng ngày của học viên.",
  ["Quản lý: giao việc, dẫn dắt đội ngũ, quản trị hiệu suất", "Lãnh đạo: điều hành, phân quyền, đội ngũ kế cận", "Ứng dụng AI cho CEO, quản lý, HR, marketing, sales"], "Xem chương trình đào tạo", ""),
 ("Tuyển dụng cấp cao", "Quản lý cấp trung trở lên", "/tuyen-dung-cap-cao/", "Vị trí then chốt chưa có người phù hợp",
  "Tìm kiếm quản lý cấp trung trở lên, bắt đầu từ việc hiểu vị trí trong tổ chức trước khi tìm người.",
  ["Phân tích vị trí từ góc nhìn tổ chức", "Đánh giá theo năng lực, không chỉ theo hồ sơ", "Bảo mật thông tin hai phía"], "Xem Tuyển dụng cấp cao", FLAG_TD),
 ("Giải pháp AI", "", "/giai-phap-ai/", "Ứng dụng AI chưa tạo ra kết quả",
  "AI bắt đầu từ bài toán kinh doanh: lộ trình, AI Agent, tự động hóa và dashboard cho quản trị. Kết nối 2 đơn vị chuyên sâu AIBIZ và AIHR.",
  ["Chiến lược và lộ trình AI", "AI Agent và tự động hóa quy trình", "Hệ thống AI cho kinh doanh và quản trị"], "Xem Giải pháp AI", ""),
]
if not SHOW_RECRUIT: fields_home = [f for f in fields_home if "tuyen-dung" not in f[2]]
rows = ""
for i, (t, sub, href, prob, desc, tags, cta, flag) in enumerate(fields_home):
    s = f"<small>{sub}</small>" if sub else ""
    imgname = href.strip("/")
    rows += f'''<article class="field-row" data-reveal style="--i:{i}">
  <figure class="pic field-row__img" data-unveil>{pic_img(imgname, "", 1600, 1067, "(min-width:64em) 17rem, (min-width:48em) 15rem, 100vw")}</figure>
  <div class="field-row__main"><h3>{t}{s}{flag}</h3><p class="field-row__problem">{desc}</p><ul class="field-row__tags" aria-label="Nội dung chính">{"".join(f"<li>{x}</li>" for x in tags)}</ul></div>
  <a class="link-arrow" href="{href}">{cta} {A}</a>
</article>'''

principles = [
 ("target", "Vừa với sức khỏe doanh nghiệp", "Giải pháp hiệu quả ở tập đoàn chưa chắc phù hợp với doanh nghiệp vừa và nhỏ. Phương án được chọn theo nguồn lực và giai đoạn phát triển của từng doanh nghiệp."),
 ("transfer", "Bàn giao để doanh nghiệp tự vận hành", "BGM bàn giao phương pháp, công cụ, tài liệu và hướng dẫn đội ngũ thực hành, để doanh nghiệp tự vận hành sau dự án."),
 ("ruler", "Đo bằng kết quả vận hành", "Mỗi giải pháp tư vấn, đào tạo" + (", tuyển dụng" if SHOW_RECRUIT else "") + " hay AI đều gắn với một kết quả vận hành cụ thể, thống nhất từ đầu."),
 ("shield", "Bảo mật thông tin", "Thông tin về hoạt động, dữ liệu và dự án của doanh nghiệp chỉ dùng cho công việc đã thống nhất, không chia sẻ cho bên thứ ba."),
 ("file", "Rõ phạm vi từ đầu", "Phạm vi, sản phẩm bàn giao và thời gian được ghi trong hợp đồng trước khi bắt đầu."),
]
pr = "".join(f'<li class="rule" data-reveal style="--i:{i}">{I[ic]}<h3>{t}</h3><p>{b}</p></li>' for i, (ic, t, b) in enumerate(principles))

eco = [("bgm.com.vn", "BGM Management &amp; AI Consulting", "Công ty mẹ: tư vấn quản trị, đào tạo quản lý, lãnh đạo và AI, " + ("tuyển dụng nhân sự cấp cao, " if SHOW_RECRUIT else "") + "định hướng giải pháp AI.", ""),
       ("aibiz.com.vn", "AIBIZ – AI for Business Growth", "Tư vấn và triển khai AI thành luồng công việc cho SME: AI Business Audit, lộ trình 30–90 ngày, AI Agent và tự động hóa cho marketing, bán hàng, vận hành.", ("https://aibiz.com.vn", "Đến AIBIZ")),
       ("aihr.com.vn", "AIHR", "Đào tạo và đồng hành để đội ngũ nhân sự tự xây dựng, quản trị AI Agent cho tuyển dụng, đào tạo, C&amp;B, KPI và báo cáo.", ("https://www.aihr.com.vn", "Đến AIHR"))]
eco_html = ""
for i, (host, name, desc, link) in enumerate(eco):
    a = f'<a class="link-arrow" href="{link[0]}" target="_blank" rel="noopener">{link[1]} {A}<span class="visually-hidden">(mở tab mới)</span></a>' if link else '<span class="eco-line__here">Trang anh/chị đang xem</span>'
    eco_html += f'<li class="eco-line" data-reveal style="--i:{i}"><span class="eco-line__host">{host}</span><h3>{name}</h3><p>{desc}</p>{a}</li>'

hero_fields = "".join(f"<li>{full}</li>" for _, full, _, _ in FIELDS)
# Phần 2 "Vấn đề" (trang-chu.md bản 4, QA TB1): khối gọn, mỗi vấn đề dẫn tới lĩnh vực tương ứng.
problems = [("Kế hoạch chưa chuyển thành kết quả", "Mục tiêu đã được xác định, nhưng cơ cấu, quy trình và cách giao việc chưa đủ để thực hiện kế hoạch.", "tvqt"),
            ("Đội ngũ quản lý thiếu công cụ điều hành", "Quyết định tập trung ở người đứng đầu; quản lý chưa quen giao việc, đánh giá hiệu suất và phát triển nhân viên.", "dt"),
            ("Vị trí then chốt chưa có người phù hợp", "Vị trí quản lý bị trống hoặc bố trí chưa phù hợp có thể làm chậm hoạt động của cả bộ phận trong nhiều tháng.", "td"),
            ("Ứng dụng AI chưa tạo ra kết quả", "Doanh nghiệp đã thử nhiều công cụ, nhưng chưa gắn với bài toán kinh doanh, dữ liệu, quy trình và tiêu chí đo lường.", "ai")]
probs_html = "".join(f'<li class="prob" data-reveal style="--i:{i}"><h3>{t}</h3><p>{b}</p></li>' for i, (t, b, k) in enumerate(problems) if k != "td" or SHOW_RECRUIT)

# Góc quản trị (blog): đọc bài ở _src/goc-quan-tri/, sinh trang danh sách, trang bài, RSS và khối "Bài viết mới"
exec(open(os.path.join(HERE, "goc_quan_tri.py"), encoding="utf-8").read())

NEWS_HTML = f'''<section class="section section--white" id="tin-tuc" aria-labelledby="tt-title"><div class="container">
  <div class="section-head section-head--split">
    <div data-reveal><p class="eyebrow">Kiến thức mới</p><h2 id="tt-title">Góc nhìn quản~trị từ BGM</h2></div>
    <p data-reveal style="--i:1"><a class="link-arrow" href="{TT_PAGE}">Xem tất cả bài viết {A}</a></p>
  </div>
  <div class="news-grid">
    <article class="news-card" data-reveal><div class="news-card__thumb">Ảnh bìa bài viết<br>[đồ họa thiết kế sau]</div><div class="news-card__body"><span class="news-card__meta">AI trong doanh nghiệp</span><h3><a href="{TT_PAGE}">AI không thay thế HR, AI chỉ thay thế tư duy HR cũ</a></h3></div></article>
    <article class="news-card" data-reveal style="--i:1"><div class="news-card__thumb">Ảnh bìa bài viết<br>[đồ họa thiết kế sau]</div><div class="news-card__body"><span class="news-card__meta">AI trong doanh nghiệp</span><h3><a href="{TT_PAGE}">Doanh nghiệp SME trước làn sóng AI: cơ hội hay thách thức?</a></h3></div></article>
    <article class="news-card" data-reveal style="--i:2"><div class="news-card__thumb">Ảnh bìa bài viết<br>[đồ họa thiết kế sau]</div><div class="news-card__body"><span class="news-card__meta">Quản trị &amp; điều hành · bài dự kiến</span><h3><a href="{TT_PAGE}">Lập kế hoạch kinh doanh năm 2027 (AOP): quy trình 6 bước cho SME</a></h3></div></article>
  </div>
</div></section>''' if SHOW_NEWS else ""
home_body = f'''
<main id="noi-dung" tabindex="-1">

<section class="hero2 on-dark" aria-labelledby="hero-title"><i class="hero2__glow hero2__glow--a" aria-hidden="true"></i><i class="hero2__glow hero2__glow--b" aria-hidden="true"></i><div class="container hero2__grid">
  <div>
    <p class="hero2__kicker hx" style="--i:0"><i aria-hidden="true"></i>BGM · Management &amp; AI Consulting</p>
    <h1 id="hero-title" class="hx" style="--i:1"><span class="nw">Nền tảng vững,</span> <br><em class="nw">tăng trưởng bền</em></h1>
    <p class="lead hx" style="--i:2">BGM tư vấn quản trị, đào tạo đội ngũ quản lý và ứng dụng AI cho doanh nghiệp. Mỗi giải pháp bắt đầu từ bước khám sức khỏe doanh nghiệp và được chọn theo giai đoạn phát triển.</p>
    <div class="hero2__cta hx" style="--i:3">
      <a class="btn btn--primary" href="#dang-ky">Đăng ký tư vấn {A}</a>
      <a class="btn btn--ghost" href="{ZALO}" target="_blank" rel="noopener">{I["chat"]} Nhắn Zalo</a>
    </div>
    <dl class="hero2__facts hx" style="--i:4" aria-label="Phương pháp BGM-OS">
      <div><dt>buổi khám sức khỏe</dt><dd><span data-count="1">01</span></dd></div>
      <div><dt>trụ quản trị</dt><dd><span data-count="5">05</span></dd></div>
      <div><dt>công cụ triển khai</dt><dd><span data-count="10">10</span></dd></div>
      <div><dt>giai đoạn phát triển</dt><dd><span data-count="4">04</span></dd></div>
    </dl>
  </div>
  <figure class="hero2__media">
    <div class="hero2__frame">{pic_img("trang-chu", "Chuyên gia Ngô Phú Mạnh trình bày ứng dụng AI trong quản trị với Ban lãnh đạo doanh nghiệp (ảnh minh họa)", 1600, 1200, "(min-width:64em) 50vw, 100vw", lazy=False, prio=True)}</div>
    <div class="hero2__card hero2__card--a"><span class="hero2__badge" aria-hidden="true">{I["pulse"]}</span><span><b>Khám sức khỏe doanh nghiệp</b><small>Điểm bắt đầu của mọi dự án</small></span></div>
    <div class="hero2__card hero2__card--b">{I["spark"]}<span><b>AI ở mọi giai đoạn</b></span></div>
  </figure>
</div></section>

<section class="section section--tight" id="van-de" aria-labelledby="vd-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Vấn đề thường gặp</p><h2 id="vd-title">{NC} vấn~đề doanh~nghiệp thường gặp khi tăng~trưởng</h2></div>
  <ul class="probs{"" if SHOW_RECRUIT else " probs--3"}">{probs_html}</ul>
</div></section>

<section class="section section--white" id="linh-vuc" aria-labelledby="lv-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">{NC} lĩnh vực</p><h2 id="lv-title">BGM đồng~hành ở {N} lĩnh~vực</h2></div>
  <div class="fields">{rows}</div>
</div></section>

<section class="section section--navy on-dark os-home" id="bgm-os" aria-labelledby="os-title"><figure class="os-home__bg" aria-hidden="true">{pic_img("bgm-os", "", 1600, 900, "100vw", extra=" data-parallax")}</figure><div class="container">
  <div class="section-head section-head--split">
    <div data-reveal><p class="eyebrow">Phương pháp BGM-OS</p><h2 id="os-title">Khám trước, triển~khai theo~giai~đoạn</h2></div>
    <p class="lead" data-reveal style="--i:1">BGM-OS là phương pháp quản trị do BGM phát triển. Mỗi dự án bắt đầu bằng bước khám, sau đó tập trung vào 5 trụ nền tảng.</p>
  </div>
  {osmap()}
  <div class="os-home__foot" data-reveal>
    {osroute()}
    <div class="os-home__route">
      <p>Lộ trình gồm 4 giai đoạn phát triển, từ Khởi lập đến Hệ thống hóa; AI được ứng dụng ở mọi giai đoạn.</p>
      <a class="btn btn--primary" href="{OS_PAGE}">Tìm hiểu BGM-OS {A}</a>
    </div>
  </div>
</div></section>

<section class="section section--white" id="bat-dau" aria-labelledby="bd-title"><div class="container offer-home">
  <div class="section-head" data-reveal><p class="eyebrow">Bắt đầu từ đâu</p><h2 id="bd-title">Bắt~đầu bằng một lần khám sức~khỏe doanh~nghiệp</h2>
    <p class="lead">Trước khi đề xuất giải pháp, BGM cùng Ban điều hành đánh giá hiện trạng theo 5 trụ của BGM-OS. Kết quả khám cho biết việc nào nên làm trước, việc nào để sau.</p></div>
  <div data-reveal style="--i:1">{kham_offer("#dang-ky", OS_PAGE + "#kham", heading_tag="h3")}</div>
</div></section>

<section class="section" id="nguyen-tac" aria-labelledby="nt-title"><div class="container split split--fill">
  <div class="section-head"><div data-reveal><p class="eyebrow">Nguyên tắc làm việc</p><h2 id="nt-title">Những điều BGM giữ trong mọi dự~án</h2></div>
    <figure class="pic split__img split__img--square" data-unveil>{pic_img("nguyen-tac-vuong", "", 1122, 1122, "(min-width:64em) 36rem, 100vw")}</figure></div>
  <ul class="rules">{pr}</ul>
</div></section>

<section class="section section--white" id="chuyen-gia" aria-labelledby="cg-title"><div class="container">
  <div class="founder">
    <figure class="founder__photo" data-reveal data-desktop-photo><img src="{PHOTO}" alt="Chân dung chuyên gia Ngô Phú Mạnh (ảnh minh họa)" width="880" height="1100" loading="lazy"></figure>
    <div data-reveal style="--i:1">
      <p class="eyebrow">Chuyên gia sáng lập</p>
      <div class="founder-id"><div class="founder-id__img"><img src="{PHOTO}" alt="" width="88" height="88" loading="lazy"></div>
        <div><h2 id="cg-title">Ngô~Phú~Mạnh</h2><p class="founder__role">Chuyên gia Tư vấn Quản trị · AI Architect</p></div></div>
      <p class="lead">BGM được sáng lập bởi Ngô Phú Mạnh, chuyên gia tư vấn quản trị doanh nghiệp, đồng thời là AI Architect, với 20 năm kinh nghiệm thực chiến. Ông tiếp cận bài toán doanh nghiệp từ góc nhìn của người từng trực tiếp quản lý và điều hành.</p>
      {FOUNDER_EXP}
      <p style="margin-top:var(--sp-5)"><a class="link-arrow" href="https://ngophumanh.com" target="_blank" rel="noopener">Xem hồ sơ chuyên gia tại ngophumanh.com {A}<span class="visually-hidden">(mở tab mới)</span></a></p>
    </div>
  </div>
</div></section>

<section class="section" id="he-sinh-thai" aria-labelledby="hst-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Hệ sinh thái BGM</p><h2 id="hst-title">BGM và 2 đơn~vị chuyên~sâu về~AI</h2></div>
  <ul class="eco-lines">{eco_html}</ul>
</div></section>

{NEWS_HTML}
{BLOG_HOME_HTML}

{consult("tvqt")}
</main>
'''
home = page("BGM – Tư vấn quản trị, đào tạo quản lý và giải pháp AI",
            "BGM tư vấn quản trị, đào tạo quản lý, lãnh đạo và AI, " + ("tuyển dụng nhân sự cấp cao " if SHOW_RECRUIT else "") + "và giải pháp AI cho doanh nghiệp theo phương pháp BGM-OS.", home_body)

# =====================================================================
# PHƯƠNG PHÁP BGM-OS (noi-dung/phuong-phap-bgm-os.md bản nháp 1)
# =====================================================================
os_principles = [("Đánh giá trước, đề xuất sau", "Mỗi dự án bắt đầu bằng bước khám. BGM không áp dụng mô hình có sẵn."),
                 ("Phù hợp với nguồn lực", "Thứ tự ưu tiên được xác định theo giai đoạn phát triển. Doanh nghiệp triển khai trước những trụ cần thiết."),
                 ("Xây nền tảng theo thứ tự", "Thứ tự xây dựng: chiến lược, tổ chức, con người, vận hành, sau cùng là dữ liệu. Mỗi trụ là nền tảng cho trụ tiếp theo."),
                 ("AI trong từng bước, đo bằng kết quả", "AI hỗ trợ ở cả 5 trụ. Hiệu quả được đo bằng kết quả vận hành đã thống nhất từ đầu.")]
osp = "".join(f'<li class="principle" data-reveal style="--i:{i}"><b aria-hidden="true">{i+1}</b><h3><span class="visually-hidden">{i+1}. </span>{t}</h3><p>{b}</p></li>' for i, (t, b) in enumerate(os_principles))

exam_steps = KHAM_STEPS  # nguồn chung với thẻ gói mở đầu (partials.py)
exam_q = [("S", "Chiến lược &amp; Mục tiêu", ["Mục tiêu năm đã được lượng hóa bằng con số và giao xuống từng phòng ban chưa?", "Doanh nghiệp có họp rà soát kế hoạch định kỳ không?"]),
          ("O", "Tổ chức &amp; Phân quyền", ["Sơ đồ tổ chức có được cập nhật theo thực tế không?", "Bao nhiêu quyết định phải chờ chủ doanh nghiệp phê duyệt?"]),
          ("P", "Con người &amp; Lãnh đạo", ["Quản lý cấp trung đã có KPI và lộ trình phát triển chưa?", "Vị trí then chốt đã có người kế nhiệm chưa?"]),
          ("R", "Quy trình &amp; Vận hành", ["Các quy trình chính đã có văn bản và được thực hiện đúng chưa?", "Báo cáo quản trị được lập trong bao lâu?"]),
          ("A", "Dữ liệu &amp; AI", ["Dữ liệu đã được tập trung về một nơi chưa?", "Việc dùng AI trong đội ngũ đã có quy định và được đo hiệu quả chưa?"])]
eq = "".join(f'<div class="exam__group"><h4><span aria-hidden="true">{L}</span>{n}</h4><ul>{"".join(f"<li>{q}</li>" for q in qs)}</ul></div>' for L, n, qs in exam_q)
es = "".join(f"<li>{x}</li>" for x in exam_steps)

tools = [  # (trụ, [(mã, tên, nội dung, AI)])
 ("S · Chiến lược &amp; Mục tiêu", [("G1", "Chiến lược &amp; kế hoạch năm", "OGSM, kế hoạch kinh doanh năm (AOP)", "Phân tích thị trường, dựng kịch bản kế hoạch"),
                                   ("G2", "Hệ thống mục tiêu", "BSC, KPI, OKR cấp doanh nghiệp và phân bổ xuống đơn vị", "Theo dõi tiến độ mục tiêu")]),
 ("O · Tổ chức &amp; Phân quyền", [("G3", "Cơ cấu &amp; chức năng nhiệm vụ", "Cơ cấu tổ chức, ma trận trách nhiệm RACI, mô tả công việc", "Soạn mô tả công việc, rà soát chồng chéo"),
                                  ("G4", "Phân quyền &amp; ra quyết định", "Phân cấp phê duyệt (DOA), cơ chế ra quyết định", "Soạn dự thảo DOA, rà soát hạn mức phê duyệt")]),
 ("P · Con người &amp; Lãnh đạo", [("G5", "Năng lực &amp; đãi ngộ", "Khung năng lực, lương 3P, đánh giá hiệu suất", "Hỗ trợ đánh giá, phân tích quỹ lương"),
                                  ("G6", "Phát triển quản lý &amp; lãnh đạo", "Đào tạo quản lý, lãnh đạo và AI; văn hóa và phong cách lãnh đạo; kế nhiệm", "Cá nhân hóa lộ trình học"),
                                  (("G7", "Tuyển dụng nhân sự cấp cao", "Tìm kiếm và đánh giá quản lý cấp trung trở lên", "Sàng lọc hồ sơ") if SHOW_RECRUIT else ("G7", "Nhân sự quản lý then chốt", "Xác định vị trí then chốt, chân dung và tiêu chí đánh giá quản lý cấp trung trở lên", "Hỗ trợ xây dựng tiêu chí đánh giá"))]),
 ("R · Quy trình &amp; Vận hành", [("G8", "Quy trình &amp; kiểm soát", "Quy trình chuẩn (SOP), cơ chế phối hợp, kiểm soát nội bộ", "Soạn quy trình, tự động hóa việc lặp lại")]),
 ("A · Dữ liệu &amp; AI", [("G9", "Báo cáo quản trị &amp; dữ liệu", "Dashboard, báo cáo quản trị", "Tổng hợp báo cáo"),
                         ("G10", "AI Agent &amp; quản trị AI", "AI Agent theo phòng ban; quy định an toàn dữ liệu và trách nhiệm", "Nền tảng cho AI trên toàn doanh nghiệp")]),
]
tb = ""
for pillar, items in tools:
    tb += '<tbody class="tools__group">'
    for j, (code, name, body, ai) in enumerate(items):
        th = f'<th class="tools__pillar" scope="rowgroup" rowspan="{len(items)}">{pillar}</th>' if j == 0 else ""
        aic = ai if ai else '<span aria-hidden="true">—</span><span class="visually-hidden">Chưa xác định</span>'
        tb += f'<tr>{th}<th class="tools__tool" scope="row"><b>{code}</b> · {name}{PENDING if code == "G7" else ""}</th><td data-label="Nội dung chính">{body}</td><td data-label="AI hỗ trợ">{aic}</td></tr>'
    tb += "</tbody>"

stages = [  # (tên, quy mô, dấu hiệu, ưu tiên, AI tiêu đề, AI nội dung)
 ("Khởi lập", "Dưới khoảng 20 người", "Chủ doanh nghiệp trực tiếp đảm nhận hầu hết công việc", "Xác định mục tiêu (G1), chuẩn hóa một số quy trình cốt lõi (G8)",
  "AI đảm nhận nhiều vị trí:", "một số AI Agent cho bán hàng, marketing, chăm sóc khách hàng và báo cáo. BGM hỗ trợ lựa chọn công việc phù hợp, đo hiệu quả và bảo đảm an toàn dữ liệu."),
 ("Tăng tốc", "Khoảng 20–100 người", "Đã có đội ngũ quản lý, quyết định vẫn tập trung ở chủ doanh nghiệp", "Phân quyền (G3, G4), KPI và lương 3P (G2, G5), đào tạo quản lý (G6)",
  "Chuẩn hóa AI:", "chuyển việc dùng AI riêng lẻ của từng cá nhân thành quy trình chung của phòng ban; tập trung dữ liệu."),
 ("Mở rộng", "Khoảng 100–300 người", "Nhiều phòng ban, chi nhánh", "Lãnh đạo và kế nhiệm (G6), " + ("tuyển dụng nhân sự cấp cao" if SHOW_RECRUIT else "nhân sự quản lý then chốt") + " (G7), kiểm soát (G8)",
  "Kết nối AI:", "dashboard quản trị, tự động hóa xuyên phòng ban, tích hợp với hệ thống sẵn có."),
 ("Hệ thống hóa", "Trên khoảng 300 người", "Cần vận hành không phụ thuộc cá nhân", "Chiến lược dài hạn (G1), dữ liệu quản trị (G9)",
  "Quản trị AI ở quy mô lớn:", "an toàn dữ liệu, phân quyền, đào tạo người dùng trên diện rộng, đo hiệu quả toàn doanh nghiệp."),
]
sg = ""
for i, (n, size, sign, prio, ait, aib) in enumerate(stages):
    sg += f'''<li class="stage" data-reveal style="--i:{i}">
  <h3><b aria-hidden="true">{i+1}</b>{n}</h3>
  <dl>
    <div class="stage__size"><dt>Quy mô tham khảo</dt><dd>{size}</dd></div>
    <div><dt>Dấu hiệu</dt><dd>{sign}</dd></div>
    <div><dt>Ưu tiên quản trị</dt><dd>{prio}</dd></div>
    <div class="stage__ai"><dt>Bài toán AI</dt><dd><strong>{ait}</strong> {aib}</dd></div>
  </dl>
</li>'''

os_fields = [("Tư vấn quản trị", "/tu-van-quan-tri/", ["G1", "G2", "G3", "G4", "G5", "G8"],
              "G1 Chiến lược &amp; kế hoạch năm · G2 Hệ thống mục tiêu · G3 Cơ cấu &amp; chức năng nhiệm vụ · G4 Phân quyền &amp; ra quyết định · G5 Năng lực &amp; đãi ngộ · G8 Quy trình &amp; kiểm soát", "Xem Tư vấn quản trị", ""),
             ("Đào tạo quản lý, lãnh đạo và AI", "/dao-tao/", ["G6"], "G6 Phát triển quản lý &amp; lãnh đạo", "Xem Đào tạo", ""),
             ("Tuyển dụng nhân sự cấp cao", "/tuyen-dung-cap-cao/", ["G7"], "G7 Tuyển dụng nhân sự cấp cao", "Xem Tuyển dụng cấp cao", FLAG_TD),
             ("Giải pháp AI", "/giai-phap-ai/", ["G9", "G10"], "G9 Báo cáo quản trị &amp; dữ liệu · G10 AI Agent &amp; quản trị AI; AI hỗ trợ trong cả 5 trụ", "Xem Giải pháp AI", "")]
if not SHOW_RECRUIT: os_fields = [f for f in os_fields if "tuyen-dung" not in f[1]]
ofs = "".join(f'''<li class="osfield" data-reveal style="--i:{i}">
  <h3>{n}{flag}</h3>
  <div><ul class="osfield__codes" aria-hidden="true">{"".join(f"<li>{c}</li>" for c in codes)}</ul><p>{desc}</p></div>
  <a class="link-arrow" href="{href}">{cta} {A}</a>
</li>''' for i, (n, href, codes, desc, cta, flag) in enumerate(os_fields))

faqs_os = [("BGM-OS có áp dụng giống nhau cho mọi doanh nghiệp không?", "Không. Mỗi doanh nghiệp bắt đầu bằng bước khám. Trụ và công cụ được chọn theo kết quả khám và giai đoạn phát triển."),
           ("Doanh nghiệp dưới 20 người có áp dụng BGM-OS được không?", "Có. Doanh nghiệp có thể bắt đầu với 1 hoặc 2 công cụ, thường là xác định mục tiêu và chuẩn hóa một số quy trình cốt lõi. Ở giai đoạn này, AI có thể đảm nhận nhiều đầu việc thay cho tuyển thêm nhân sự."),
           ("BGM-OS khác gì các công cụ như BSC, KPI, OKR?", "BGM-OS không thay thế các công cụ đó. Phương pháp sắp xếp chúng theo thứ tự và giai đoạn phù hợp, bổ sung bước khám và vai trò của AI trong từng trụ."),
           ("BGM có cam kết kết quả bằng con số không?", "BGM không cam kết trước kết quả bằng con số. Tiêu chí đánh giá của từng công cụ được hai bên thống nhất trước khi triển khai."),
           ("Doanh nghiệp có cần gửi tài liệu nội bộ để đăng ký khám không?", "Không. Khi đăng ký chỉ cần mô tả ngắn tình hình doanh nghiệp. Tài liệu nội bộ chỉ trao đổi sau khi hai bên thống nhất phạm vi và cam kết bảo mật.")]

KHAM = "Đăng ký khám sức khỏe doanh nghiệp"
os_toc = [("nguyen-ly", "4 nguyên lý"), ("kham", "Khám sức khỏe doanh nghiệp"), ("cong-cu", "5 trụ, 10 công cụ"),
          ("giai-doan", "4 giai đoạn phát triển"), ("linh-vuc", f"{NC} lĩnh vực"), ("hoi-dap", "Câu hỏi thường gặp")]
os_toc_html = "".join(f'<li><a href="#{a}"><b>{i+1:02d}</b>{t}</a></li>' for i, (a, t) in enumerate(os_toc))

os_body = f'''
<main id="noi-dung" tabindex="-1">
<section class="page-hero os-hero page-hero--img">{hero_bg("BGM-OS")}<div class="container">
  <nav class="breadcrumb" aria-label="Đường dẫn"><ol><li><a href="/">Trang chủ</a></li><li><span aria-current="page">Phương pháp BGM-OS</span></li></ol></nav>
  <div class="page-hero__grid">
    <div>
      <p class="eyebrow" data-reveal>Phương pháp của BGM</p>
      <h1 data-reveal style="--i:1">Phương~pháp BGM-OS</h1>
      <p class="os-hero__sub" data-reveal style="--i:1">Khám trước, triển~khai theo~giai~đoạn phát~triển.</p>
      <p class="lead" data-reveal style="--i:2">BGM-OS là phương pháp quản trị do BGM phát triển, dựa trên kinh nghiệm quản lý, đào tạo, nhân sự và tư vấn quản trị của chuyên gia sáng lập. Phương pháp gồm một bước khám sức khỏe doanh nghiệp, 5 trụ quản trị và 10 công cụ. Doanh nghiệp không cần triển khai đồng thời cả 5 trụ: thứ tự ưu tiên được xác định theo kết quả khám và giai đoạn phát triển.</p>
      <div class="hero-actions" data-reveal style="--i:3"><a class="btn btn--primary btn--wrap" href="#dang-ky">{KHAM} {A}</a><a class="btn btn--ghost" href="{ZALO}" target="_blank" rel="noopener">{I["chat"]} Nhắn Zalo</a></div>
    </div>
    <nav class="toc" aria-label="Trong trang này" data-reveal style="--i:2"><h2>Trong trang này</h2><ol>{os_toc_html}</ol></nav>
  </div>
  {osmap(True, "BGM-OS gồm một bước khám, 5 trụ quản trị và 10 công cụ (G1–G10). 5 trụ được sắp xếp theo thứ tự xây dựng nền tảng: chiến lược, tổ chức, con người, vận hành và dữ liệu.", g0="h2")}
</div></section>

<section class="section section--tight infographic" id="toan-canh" aria-label="Toàn cảnh phương pháp BGM-OS"><div class="container">
  <figure class="infographic__fig" data-unveil>{infog_pic("bgm-os-mo-hinh-v2", "Sơ đồ phương pháp BGM-OS: G0 Khám sức khỏe doanh nghiệp, chấm điểm 5 trụ và lập bản đồ ưu tiên; 5 trụ S Chiến lược và Mục tiêu, O Tổ chức và Phân quyền, P Con người và Lãnh đạo, R Quy trình và Vận hành, A Dữ liệu và AI với 10 công cụ G1 đến G10; 4 giai đoạn phát triển: Khởi lập, Tăng tốc, Mở rộng, Hệ thống hóa")}</figure>
</div></section>

<section class="section section--white" id="nguyen-ly" aria-labelledby="nl-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Nguyên lý</p><h2 id="nl-title">4 nguyên~lý của BGM-OS</h2></div>
  <ol class="principles">{osp}</ol>
</div></section>

<section class="section" id="kham" aria-labelledby="kham-title"><div class="container exam">
  <div class="exam__intro" data-reveal>
    <p class="eyebrow">G0 · Bước đầu tiên</p>
    <h2 id="kham-title">Khám sức~khỏe doanh~nghiệp</h2>
    <p class="lead">Bước khám giúp doanh nghiệp và BGM thống nhất đánh giá về hiện trạng trước khi lựa chọn giải pháp.</p>
    <h3>Bước khám gồm</h3>
    <ol class="exam__steps">{es}</ol>
    <p class="exam__ai">AI hỗ trợ tổng hợp kết quả khảo sát và phân tích tài liệu nội bộ (khi doanh nghiệp đồng ý cung cấp).</p>
    {kham_offer("#dang-ky")}
  </div>
  <div class="exam__sheet" data-reveal style="--i:1">
    <h3>Một số câu~hỏi khám theo từng trụ</h3>
    {eq}
  </div>
</div></section>

<section class="section section--white" id="cong-cu" aria-labelledby="cc-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">5 trụ và 10 công cụ</p><h2 id="cc-title">5 trụ, 10 công~cụ</h2>
    <p class="lead">Mỗi công cụ có thể triển khai riêng hoặc kết hợp, theo bản đồ ưu tiên sau bước khám.</p></div>
  <div class="tools-wrap" data-reveal>
    <table class="tools">
      <caption class="visually-hidden">10 công cụ BGM-OS theo 5 trụ: nội dung chính và phần AI hỗ trợ</caption>
      <thead><tr><th scope="col">Trụ</th><th scope="col">Công cụ</th><th scope="col">Nội dung chính</th><th scope="col">AI hỗ trợ</th></tr></thead>
      {tb}
    </table>
  </div>
  <p class="note">{todo("XÁC NHẬN", "G4 chưa có ý “AI hỗ trợ” trong bản đặc tả, bổ sung nếu muốn")}</p>
</div></section>

<section class="section" id="giai-doan" aria-labelledby="gd-title"><div class="container">
  <div class="section-head section-head--duo" data-reveal><p class="eyebrow">Lộ trình theo giai đoạn</p><h2 id="gd-title">4 giai~đoạn phát~triển</h2>
    <p class="lead">Giai đoạn phát triển không quyết định mức độ sử dụng AI, mà quyết định bài toán AI cần giải. Doanh nghiệp nhỏ ứng dụng AI rộng và nhanh ở bán hàng, marketing, báo cáo, thay cho tuyển thêm nhân sự. Doanh nghiệp lớn ứng dụng AI chuyên sâu và có kiểm soát.</p></div>
  <ol class="stages">{sg}</ol>
  <p class="note">Mốc quy mô chỉ mang tính tham khảo. Giai đoạn và ưu tiên của từng doanh nghiệp được xác định sau bước khám.</p>
</div></section>

<section class="section section--white" id="linh-vuc" aria-labelledby="lv-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">BGM-OS và {N} lĩnh vực</p><h2 id="lv-title">Một phương~pháp, {N} lĩnh~vực</h2>
    <p class="lead">{NC} lĩnh vực của BGM là các công cụ trong cùng một phương pháp. Doanh nghiệp có thể bắt đầu từ một lĩnh vực và mở rộng khi cần.</p></div>
  <ul class="osfields">{ofs}</ul>
</div></section>

<section class="section" id="nguon-goc" aria-labelledby="ng-title"><div class="container split">
  <div class="section-head" data-reveal><p class="eyebrow">Nguồn gốc phương pháp</p><h2 id="ng-title">Phương~pháp từ kinh~nghiệm thực~tiễn</h2></div>
  <div data-reveal style="--i:1">
    <p class="lead">BGM-OS do BGM phát triển, dựa trên kinh nghiệm quản lý, đào tạo, nhân sự và tư vấn quản trị của chuyên gia sáng lập Ngô Phú Mạnh. Các công cụ trong BGM-OS sử dụng những phương pháp quản trị phổ biến như OGSM, BSC, KPI, OKR, RACI và lương 3P, được sắp xếp theo thứ tự và giai đoạn phát triển của doanh nghiệp.</p>
    <p style="margin-top:var(--sp-5)"><a class="link-arrow" href="https://ngophumanh.com" target="_blank" rel="noopener">Xem hồ sơ chuyên gia tại ngophumanh.com {A}<span class="visually-hidden">(mở tab mới)</span></a></p>
  </div>
</div></section>

<section class="section section--white" id="hoi-dap" aria-labelledby="faq-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Câu hỏi thường gặp</p><h2 id="faq-title">Câu hỏi về BGM-OS</h2></div>
  <div class="faq" data-reveal style="--i:1">{faq_html(faqs_os)}</div>
</div></section>

{consult("kham", "Bắt~đầu bằng bước khám", "Anh/chị mô tả ngắn tình hình doanh nghiệp. BGM sẽ liên hệ để trao đổi về bước khám sức khỏe doanh nghiệp.", btn=KHAM, eyebrow="Khám sức khỏe doanh nghiệp")}
</main>
'''
ospage = page("Phương pháp BGM-OS: khám sức khỏe doanh nghiệp | BGM",
              "BGM-OS gồm bước khám sức khỏe doanh nghiệp, 5 trụ quản trị và 10 công cụ, áp dụng theo giai đoạn phát triển. AI có mặt ở mọi giai đoạn.",
              os_body, "os", ("Đăng ký khám", "#dang-ky"), path=OS_PAGE, crumbs=[("Phương pháp BGM-OS", OS_PAGE)], faqs=faqs_os)

# =====================================================================
# TƯ VẤN QUẢN TRỊ (noi-dung/tu-van-quan-tri.md bản 2)
# =====================================================================
signs_tv = ["<strong>Kế hoạch chưa chuyển thành kết quả.</strong> Kế hoạch năm đã có chỉ tiêu, nhưng cơ cấu, quy trình và cách giao việc chưa đủ để thực hiện.",
            "<strong>Quyết định tập trung ở người đứng đầu.</strong> Quyền hạn của đội ngũ quản lý chưa được xác định rõ, nên phần lớn quyết định phải chờ chủ doanh nghiệp phê duyệt.",
            "<strong>Phối hợp giữa các phòng ban chưa thông suốt.</strong> Mỗi bộ phận hoàn thành phần việc của mình, nhưng công việc chung vẫn chậm và trách nhiệm khi phát sinh lỗi chưa rõ.",
            "<strong>KPI chưa được dùng trong điều hành.</strong> Hệ thống chỉ tiêu nhiều, đánh giá còn hình thức, lương thưởng chưa gắn với kết quả.",
            "<strong>Cơ cấu tổ chức chưa theo kịp quy mô.</strong> Doanh nghiệp đã mở thêm chi nhánh, ngành hàng và tăng nhân sự, nhưng sơ đồ tổ chức và quy chế chưa được điều chỉnh tương ứng."]
fit_tv = ["Doanh nghiệp đang tăng trưởng hoặc chuẩn bị mở rộng quy mô.",
          "Doanh nghiệp có nhiều ngành hàng, nhiều đơn vị hoặc nhiều địa điểm cần một cách quản trị thống nhất.",
          "Doanh nghiệp muốn tái cấu trúc để bộ máy gọn hơn, rõ trách nhiệm hơn.",
          "Ban điều hành cần một hệ thống quản trị đủ sức đưa chiến lược vào vận hành hằng ngày."]
tv_rules = [("Có hệ thống", "Xem xét doanh nghiệp như một tổng thể, bảo đảm chiến lược, tổ chức, quy trình, con người và công nghệ thống nhất với nhau."),
            ("Bài bản nhưng vừa sức", "Chọn phần phương pháp doanh nghiệp đủ nguồn lực vận hành và triển khai trước phần có tác động lớn nhất."),
            ("Bàn giao để tự vận hành", "Hệ thống được xây cùng đội ngũ doanh nghiệp và bàn giao để đội ngũ tự vận hành, không phụ thuộc vào đơn vị tư vấn.")]
tvr = "".join(f'<li class="mini-rule" data-reveal style="--i:{i}"><h3>{t}</h3><p>{b}</p></li>' for i, (t, b) in enumerate(tv_rules))
# Mã công cụ BGM-OS gắn với từng nhóm phạm vi (theo bảng 10 công cụ — đề xuất trình bày của UI/UX, CEO xác nhận)
groups = [
 ("G1 · G2", "chien-luoc", "Chiến lược và thực thi", ["Xác định chiến lược, mục tiêu và kế hoạch kinh doanh năm (AOP — kế hoạch hoạt động năm).", "Xây dựng BSC/KPI hoặc OKR cấp doanh nghiệp, phân bổ mục tiêu xuống từng đơn vị."]),
 ("G3 · G4", "to-chuc", "Thiết kế tổ chức và hệ thống quản trị", ["Thiết kế mới hoặc tái cấu trúc cơ cấu tổ chức.", "Chức năng, nhiệm vụ từng bộ phận; ma trận trách nhiệm RACI và phân cấp phê duyệt DOA.", "Phân quyền và cơ chế ra quyết định."]),
 ("G5", "nhan-luc", "Quản trị nguồn nhân lực và phát triển năng lực tổ chức", ["Hệ thống quản trị nhân sự: chính sách, đánh giá hiệu suất cá nhân, lương 3P và đãi ngộ.", "Khung năng lực cho các vị trí.", "Quản trị nhân tài và kế hoạch kế nhiệm.", "Hệ thống đào tạo theo năng lực: khảo sát nhu cầu, eLearning, đánh giá sau đào tạo."]),
 ("G8", "van-hanh", "Nâng cao hiệu quả vận hành", ["Quy trình, phối hợp liên phòng ban và cơ chế kiểm soát.", "Chuỗi giá trị và các điểm bàn giao giữa bộ phận.", "Chỉ số vận hành và cải tiến liên tục."]),
]
SCOPE_SUB = {"chien-luoc": ["chien-luoc-ke-hoach-nam", "bsc-kpi-okr"], "to-chuc": ["co-cau-to-chuc-phan-quyen"], "nhan-luc": ["luong-3p", "khung-nang-luc"], "van-hanh": ["quy-trinh-van-hanh"]}
sc = "".join(f'<article class="scope" id="{a}" data-reveal style="--i:{i}"><span class="scope__code">{c}</span><h3>{t}</h3><ul>{li(it)}</ul><div class="scope__more">{sub_links("tvqt", SCOPE_SUB[a])}</div></article>' for i, (c, a, t, it) in enumerate(groups))
s4 = [("Trao đổi ban đầu", "BGM lắng nghe mục tiêu kinh doanh, vấn đề đang gặp, mức ảnh hưởng tới kết quả và những cách doanh nghiệp đã thử."),
      ("Khám sức khỏe doanh nghiệp", "Đánh giá hiện trạng theo 5 trụ của BGM-OS: thu thập dữ liệu, phỏng vấn các cấp, chấm điểm và tìm nguyên nhân gốc thay vì xử lý triệu chứng."),
      ("Xây dựng phương án", "Đề xuất giải pháp khớp với chiến lược, nguồn lực và năng lực đội ngũ; thống nhất phần làm trước, phần làm sau."),
      ("Triển khai và đồng hành", "Tùy phạm vi hợp đồng, BGM tư vấn, thiết kế hệ thống, hướng dẫn hoặc cùng đội ngũ doanh nghiệp thực hiện.")]
dl = "".join(f'<li>{C}{x}</li>' for x in ["Báo cáo chẩn đoán hiện trạng", "Phương án tái cấu trúc và sơ đồ tổ chức", "Chức năng, nhiệm vụ các bộ phận", "Ma trận phân quyền", "Bộ quy trình", "Hệ thống KPI", "Kế hoạch triển khai", "Tài liệu hướng dẫn vận hành"])
combo_tv = [("Đào tạo", "Khi hệ thống quản trị mới được đưa vào áp dụng, BGM thiết kế chương trình đào tạo để đội ngũ quản lý vận hành.", "/dao-tao/", "Xem Đào tạo", ""),
            ("Tuyển dụng cấp cao", "Khi cơ cấu mới có vị trí quản lý chưa có người đảm nhiệm, BGM hỗ trợ tìm kiếm ứng viên theo mô tả công việc đã thiết kế.", "/tuyen-dung-cap-cao/", "Xem Tuyển dụng cấp cao", FLAG_TD),
            ("Giải pháp AI", "Khi quy trình đã được chuẩn hóa, giải pháp AI giúp rút ngắn thời gian xử lý và giảm thao tác thủ công.", "/giai-phap-ai/", "Xem Giải pháp AI", "")]
if not SHOW_RECRUIT: combo_tv = [c for c in combo_tv if "tuyen-dung" not in c[2]]
def combo_html(items):
    return "".join(f'<li class="combo" data-reveal style="--i:{i}"><h3>{t}{fl}</h3><p>{b}</p><a class="link-arrow" href="{h}">{c} {A}</a></li>' for i, (t, b, h, c, fl) in enumerate(items))
faqs_tv = [("Dịch vụ phù hợp với doanh nghiệp thuộc ngành nào?", "BGM không giới hạn ngành. Phạm vi tư vấn được xác định theo năng lực và nguồn lực triển khai thực tế của từng doanh nghiệp."),
           ("Một dự án tư vấn kéo dài bao lâu?", "Thời gian và sản phẩm bàn giao được thống nhất theo phạm vi từng hợp đồng, sau buổi trao đổi đầu tiên và bước khảo sát hiện trạng."),
           ("BGM có áp dụng nguyên mô hình của tập đoàn lớn không?", "Không. Giải pháp hiệu quả ở tập đoàn chưa chắc vừa với doanh nghiệp vừa và nhỏ. BGM chọn phương án theo chiến lược, nguồn lực, năng lực đội ngũ và giai đoạn phát triển của doanh nghiệp."),
           ("Sau dự án, doanh nghiệp có tự vận hành được không?", "Đây là mục tiêu của mỗi dự án. Mỗi hệ thống đều có tài liệu hướng dẫn và được bàn giao cho người phụ trách phía doanh nghiệp; nếu cần, BGM thiết kế thêm chương trình đào tạo cho đội quản lý."),
           ("Có cần gửi tài liệu nội bộ trước buổi trao đổi đầu tiên không?", "Không. Buổi đầu chỉ cần mô tả bài toán. Tài liệu nội bộ chỉ trao đổi sau khi hai bên thống nhất phạm vi và cam kết bảo mật."),
           ("Chi phí được tính như thế nào?", "Báo giá theo nhu cầu và phạm vi công việc; không có bảng giá cố định.")]

tv_body = f'''
<main id="noi-dung" tabindex="-1">
{page_hero("Tư vấn quản trị", "Tư~vấn quản~trị bài~bản, vừa~với sức~khỏe doanh~nghiệp",
  "BGM không áp dụng mô hình có sẵn. Mỗi dự án bắt đầu từ việc phân tích mô hình kinh doanh, nguồn lợi nhuận và những yếu tố đang cản trở mục tiêu. Trên cơ sở đó, BGM xác định nội dung cần điều chỉnh: chiến lược, cơ cấu tổ chức, quy trình, phân quyền hay năng lực đội ngũ.",
  "Gửi yêu cầu tư vấn", [("goi-dich-vu", "6 gói tư vấn"), ("dau-hieu", "Dấu hiệu cần tư vấn"), ("cach-nhin", "Cách BGM nhìn doanh nghiệp"), ("pham-vi", "4 nhóm việc"), ("quy-trinh", "Quy trình"), ("ban-giao", "Sản phẩm bàn giao"), ("hoi-dap", "Câu hỏi thường gặp")])}

{pkg_section("tvqt", "6 gói tư~vấn quản~trị", "Mỗi gói giải quyết một nhóm vấn đề và có thể làm riêng hoặc nối tiếp nhau. Doanh nghiệp chưa rõ nên bắt đầu từ đâu có thể đăng ký Khám sức khỏe doanh nghiệp.")}

<section class="section section--white" id="dau-hieu" aria-labelledby="dh-title"><div class="container signs">
  <div data-reveal>
    <p class="eyebrow">Dấu hiệu cần tư vấn</p>
    <h2 id="dh-title" class="h2">Dấu hiệu doanh~nghiệp cần tư~vấn quản~trị</h2>
    <ul class="check-list">{li(signs_tv, DOT)}</ul>
  </div>
  <div data-reveal style="--i:1">
    <p class="eyebrow">Phù hợp với</p>
    <h2 class="h2 h2--sm">Dành cho chủ doanh~nghiệp, CEO và Ban điều~hành</h2>
    <ul class="plain-list">{"".join(f"<li>{x}</li>" for x in fit_tv)}</ul>
  </div>
</div></section>

<section class="section" id="cach-nhin" aria-labelledby="cn-title"><div class="container">
  <div class="section-head section-head--duo" data-reveal><p class="eyebrow">Cách BGM nhìn doanh nghiệp</p><h2 id="cn-title">Đánh giá hiện~trạng trước khi đề~xuất giải~pháp</h2>
    <p class="lead">Mỗi doanh nghiệp có quy mô, nguồn lực, năng lực đội ngũ và giai đoạn phát triển khác nhau. Một hệ thống hiệu quả ở tập đoàn có thể trở thành gánh nặng thủ tục với doanh nghiệp vừa và nhỏ. Vì vậy, BGM làm việc theo 3 nguyên tắc:</p></div>
  <ul class="mini-rules">{tvr}</ul>
  {os_link(["G1", "G2", "G3", "G4", "G5", "G8"], "Tư vấn quản trị gồm 6 công cụ: G1 Chiến lược &amp; kế hoạch năm · G2 Hệ thống mục tiêu · G3 Cơ cấu &amp; chức năng nhiệm vụ · G4 Phân quyền &amp; ra quyết định · G5 Năng lực &amp; đãi ngộ · G8 Quy trình &amp; kiểm soát.")}
</div></section>

<section class="section section--white" id="pham-vi" aria-labelledby="pv-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Phạm vi tư vấn</p><h2 id="pv-title">4 nhóm việc BGM tư~vấn</h2></div>
  <div class="scope-grid">{sc}</div>
  <div class="approach" data-reveal><h3>Xuyên suốt cả 4 nhóm</h3><ul><li>Chẩn đoán hiện trạng để xác định đúng vấn đề quản trị</li><li>Chú ý văn hóa doanh nghiệp và quản trị thay đổi</li><li>Hỗ trợ triển khai các thay đổi về tổ chức</li></ul></div>
</div></section>

<section class="section" id="quy-trinh" aria-labelledby="qt4-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Quy trình làm việc</p><h2 id="qt4-title">4 bước, từ trao~đổi đến triển~khai</h2></div>
  <div class="steps steps--4"><div class="steps__track" aria-hidden="true"><i></i></div><ol>{steps_html(s4)}</ol></div>
  <p class="note">{todo("XÁC NHẬN", "bước 02 có “phỏng vấn các cấp” đúng cách làm thực tế")}</p>
</div></section>

<section class="section section--white" id="ban-giao" aria-labelledby="sp-title"><div class="container">
  <div class="section-head" data-reveal style="margin-bottom:0"><p class="eyebrow">Sản phẩm bàn giao</p><h2 id="sp-title">Doanh~nghiệp nhận được gì</h2><p class="lead">Tùy phạm vi đã thống nhất, sản phẩm có thể gồm:</p></div>
  <ul class="deliver" data-reveal style="--i:1">{dl}</ul>
  <p class="note">Thời gian thực hiện và danh mục sản phẩm cụ thể được ghi trong từng hợp đồng. <strong>Chi phí:</strong> BGM báo giá theo nhu cầu và phạm vi công việc của từng doanh nghiệp; không áp dụng bảng giá cố định.</p>
</div></section>

<section class="section" aria-labelledby="mg-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Kết hợp với {NREST} lĩnh vực còn lại</p><h2 id="mg-title">Phối~hợp với các lĩnh~vực khác</h2></div>
  <ul class="combos">{combo_html(combo_tv)}</ul>
</div></section>

<section class="section section--white" aria-labelledby="kn-title"><div class="container split">
  <div class="section-head" data-reveal><p class="eyebrow">Kinh nghiệm của chuyên gia sáng lập</p><h2 id="kn-title">Ngô~Phú~Mạnh</h2></div>
  <div data-reveal style="--i:1">
    <p class="lead">Chuyên gia sáng lập BGM, ông Ngô Phú Mạnh, có 18 năm ở các vị trí quản lý, từng đảm nhiệm các vai trò Quản lý Đào tạo, Giám đốc Nhân sự, Giám đốc Vận hành tại các tập đoàn IT Japan Academy, Trí Việt, Thaco - Trường Hải, Eurowindow, Mavin Group, Vinphaco và A&amp;T Group. Ông nguyên là Trưởng ban Đào tạo và Phát triển, Ban Thu hút và Tuyển dụng nhân tài - Hiệp hội nhân sự HRA. Ông từng tham gia triển khai các dự án chuyển đổi số quản trị nhân sự (HRM) và ERP SAP S/4HANA.</p>
    <p style="margin-top:var(--sp-4)"><a class="link-arrow" href="https://ngophumanh.com" target="_blank" rel="noopener">Xem hồ sơ chuyên gia tại ngophumanh.com {A}<span class="visually-hidden">(mở tab mới)</span></a></p>
  </div>
</div></section>

<section class="section" id="hoi-dap" aria-labelledby="faq-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Câu hỏi thường gặp</p><h2 id="faq-title">Câu hỏi về tư~vấn quản~trị</h2></div>
  <div class="faq" data-reveal style="--i:1">{faq_html(faqs_tv)}</div>
</div></section>

{consult("tvqt", "Bắt~đầu bằng một buổi trao~đổi", "Anh/chị cho biết mục tiêu và những trở ngại doanh nghiệp đang gặp. BGM sẽ cùng xác định điểm bắt đầu và phần việc phù hợp với nguồn lực để triển khai trước.", btn="Gửi yêu cầu tư vấn")}
</main>
'''
tvqt = page("Tư vấn quản trị doanh nghiệp bài bản, vừa sức | BGM", "BGM tư vấn quản trị theo sức khỏe doanh nghiệp: chẩn đoán, chiến lược và AOP, cơ cấu, phân quyền, quy trình, KPI/OKR, hệ thống nhân sự và vận hành.", tv_body, "tvqt", ("Đăng ký tư vấn", "#dang-ky"), "Gửi yêu cầu", path="/tu-van-quan-tri/", crumbs=[("Tư vấn quản trị", "/tu-van-quan-tri/")], faqs=faqs_tv)

# =====================================================================
# ĐÀO TẠO QUẢN LÝ, LÃNH ĐẠO VÀ AI (noi-dung/dao-tao.md bản 2)
# =====================================================================
who_dt = ["<strong>CEO, chủ doanh nghiệp và Ban điều hành</strong> — người đặt hướng đi và quyết định cách tổ chức bộ máy.",
          "<strong>Trưởng, phó phòng, quản lý bộ phận và trưởng nhóm</strong> — người chuyển mục tiêu thành nhiệm vụ cụ thể cho từng nhân viên.",
          "<strong>HRD, HRM và người phụ trách hệ thống nhân sự</strong> — người xây dựng công cụ giúp quản lý giao việc, đánh giá và trả lương có căn cứ.",
          "<strong>Các phòng ban cần ứng dụng AI vào công việc hằng ngày</strong> — nhân sự, marketing, kinh doanh."]
programs = [  # nhóm, nhãn, tên, phụ đề, đối tượng, giá trị, thêm. Lấy đúng từ ngophumanh.com/dao-tao (18/12/2026), không thêm nội dung.
 ("quan-tri", "Chương trình quản trị", "Quản trị và điều hành doanh nghiệp dành cho CEO", "Thiết kế tổ chức, phân quyền và xây dựng đội ngũ kế cận", "CEO, chủ doanh nghiệp.",
  "CEO xác định những quyết định đang dồn lên mình, phân quyền cho đội ngũ quản lý và thiết lập cơ chế kiểm soát sau phân quyền. Qua đó, doanh nghiệp giảm phụ thuộc vào người đứng đầu và chủ động chuẩn bị nhân sự cho các vị trí trọng yếu.", ""),
 ("quan-tri", "Chương trình quản trị", "Năng lực quản lý cấp trung", "Giao việc, dẫn dắt đội ngũ và quản trị hiệu suất", "Trưởng, phó phòng và quản lý bộ phận.",
  "Người quản lý biết chuyển mục tiêu của phòng thành cam kết cụ thể của từng nhân viên, giao rõ quyền hạn và theo dõi tiến độ. Khi kết quả lệch kế hoạch, quản lý biết cách phản hồi, hỗ trợ và điều chỉnh trước khi trễ hạn.", ""),
 ("quan-tri", "Chương trình quản trị", "Xây dựng hệ thống quản trị nhân sự cho SME", "Cơ cấu tổ chức, KPI và lương 3P", "HRD, HRM và cán bộ phụ trách hệ thống.",
  "Học viên thực hành thiết kế đồng bộ chức năng, mô tả công việc, KPI và nguyên tắc trả lương cho một vị trí điển hình. Doanh nghiệp có mẫu để nhân rộng, giúp quản lý giao đúng trách nhiệm, đánh giá có căn cứ và giải thích được cách trả lương.", ""),
 ("ai", "Chương trình ứng dụng AI", "AI For CEO", "Chiến lược ứng dụng AI và AI Agent cho doanh nghiệp SME", "CEO, chủ doanh nghiệp và ban điều hành.",
  "CEO biết chọn bài toán đáng đầu tư dựa trên chi phí hiện tại, giá trị kỳ vọng và mức độ sẵn sàng của dữ liệu. Đầu ra là kế hoạch thí điểm 90 ngày với ngân sách, người chịu trách nhiệm và tiêu chí để quyết định mở rộng hay dừng.", ""),
 ("ai", "Chương trình ứng dụng AI", "AI cho nhà quản lý", "Giao việc và giám sát AI Agent trong phòng ban", "Quản lý cấp trung, trưởng nhóm.",
  "Quản lý biết giao cho AI Agent một công việc lặp lại như tổng hợp báo cáo tuần, đối chiếu kế hoạch và đánh dấu việc chậm. Nhờ truy được nguồn số liệu và nhận diện điểm cần xác minh, quản lý có thêm thời gian xử lý vướng mắc và hỗ trợ nhân viên.", ""),
 ("ai", "Chương trình ứng dụng AI", "AI HR Thực chiến", "Xây dựng và vận hành đội AI Agent cho phòng nhân sự", "HRD, quản lý và chuyên viên nhân sự.",
  "Phòng HR biết chia một quy trình thành các bước AI có thể đảm nhiệm và các điểm cần người duyệt. Học viên thực hành xây Agent kiểm tra hồ sơ, phát hiện thông tin thiếu và bàn giao đúng người, sau đó đo thời gian xử lý và số hồ sơ phải làm lại.",
  f'<a class="link-arrow" href="https://www.aihr.com.vn" target="_blank" rel="noopener">Chương trình AI HR chuyên sâu tại aihr.com.vn {A}<span class="visually-hidden">(mở tab mới)</span></a>'),
 ("ai", "Chương trình ứng dụng AI", "AI cho Marketing", "Triển khai và tối ưu chiến dịch với AI Agent", "Quản lý và đội ngũ Marketing.",
  "Đội Marketing biết dùng Agent để phân tích phản hồi khách hàng, tìm căn cứ cho thông điệp và phát triển nội dung theo định hướng thương hiệu. Sau chiến dịch, đội ngũ có thể đối chiếu kết quả từng thông điệp để quyết định nội dung nào nên tiếp tục đầu tư.", ""),
 ("ai", "Chương trình ứng dụng AI", "AI cho Sales", "Quản lý cơ hội bán hàng và chăm sóc khách hàng với AI Agent", "Quản lý kinh doanh và nhân viên bán hàng.",
  "Sau mỗi cuộc gặp, nhân viên biết dùng Agent để ghi nhận nhu cầu, theo dõi cam kết, chuẩn bị thư chăm sóc và nhắc bước tiếp theo. Quản lý kinh doanh nhìn được cơ hội nào đang chững lại, vướng ở đâu và cần hỗ trợ việc gì.", ""),
]
COURSE_SLUG = {"Quản trị và điều hành doanh nghiệp dành cho CEO": "quan-tri-dieu-hanh-cho-ceo", "Năng lực quản lý cấp trung": "nang-luc-quan-ly-cap-trung",
               "Xây dựng hệ thống quản trị nhân sự cho SME": "he-thong-quan-tri-nhan-su-sme", "AI For CEO": "ai-for-ceo", "AI cho nhà quản lý": "ai-cho-nha-quan-ly",
               "AI HR Thực chiến": "ai-hr-thuc-chien", "AI cho Marketing": "ai-cho-marketing", "AI cho Sales": "ai-cho-sales"}
def course_href(name): return "/dao-tao/" + COURSE_SLUG[name] + "/"
def program_card(i, g, gl, name, sub, who, val, more, filt=True):
    return f'''<article class="program"{f' data-group="{g}"' if filt else ""} data-reveal style="--i:{i % 2}">
  <span class="program__group">{gl}</span>
  <h3><a href="{course_href(name)}">{name}</a><span>{sub}</span></h3>
  <p class="program__value">{val}</p>
  <p class="program__who"><b>Đối tượng:</b> {who}</p>
  <a class="link-arrow" href="{course_href(name)}">Xem chi tiết khóa học {A}</a>
  {more}
</article>'''
pg = "".join(program_card(i, *p) for i, p in enumerate(programs))
dt_steps = [("Khảo sát nhu cầu", "Xác định học viên là ai, đang thiếu năng lực gì, doanh nghiệp mong đợi thay đổi gì."),
            ("Thiết kế chương trình", "Nội dung, bài tập, tình huống theo ngành nghề và công việc thực tế."),
            ("Tổ chức đào tạo", "In-house, workshop, chuyên đề thực hành hoặc huấn luyện."),
            ("Đánh giá", "Báo cáo đánh giá sau đào tạo khi nằm trong phạm vi đã thống nhất.")]
faqs_dt = [("Có lịch khai giảng hoặc lớp mở sẵn không?", "Hiện các chương trình được thiết kế và tổ chức theo nhu cầu của từng doanh nghiệp; lịch học thống nhất khi chốt chương trình."),
           ("Một khóa học kéo dài bao lâu?", "Thời lượng theo yêu cầu và nội dung chương trình; BGM đề xuất cụ thể sau bước khảo sát nhu cầu."),
           ("Chi phí được tính như thế nào?", "Báo giá theo chương trình, số lượng và đối tượng học viên, hình thức tổ chức."),
           ("BGM có tư vấn xây dựng hệ thống đào tạo nội bộ không?", "Có. Nội dung này thuộc dịch vụ Tư vấn quản trị, nhóm “Quản trị nguồn nhân lực và phát triển năng lực tổ chức”.")]
dt_formats = [("Đào tạo nội bộ (in-house)", "cho đội ngũ của một doanh nghiệp"), ("Workshop", "giải quyết một bài toán cụ thể"),
              ("Chuyên đề thực hành", "trên tài liệu, biểu mẫu của chính doanh nghiệp"), ("Huấn luyện theo nhu cầu", "cho cá nhân hoặc nhóm quản lý")]
dt_deliver = "".join(f'<li>{C}{x}</li>' for x in ["Chương trình đào tạo thiết kế riêng", "Tài liệu học tập", "Bài tập tình huống", "Biểu mẫu để áp dụng ngay sau khóa", "Báo cáo đánh giá (nếu có trong phạm vi)"])

dt_body = f'''
<main id="noi-dung" tabindex="-1">
{page_hero("Đào tạo quản lý, lãnh đạo và AI", "Đào~tạo quản~lý, lãnh~đạo và~AI gắn~với thực~tế công~việc",
  "Chương trình của BGM không xuất phát từ giáo trình có sẵn. BGM khảo sát trước để xác định đối tượng học viên, năng lực cần bổ sung và kết quả doanh nghiệp mong đợi sau khóa học. Nội dung được thiết kế theo ngành nghề, công việc và trình độ thực tế của học viên.",
  "Gửi yêu cầu đào tạo", [("chuong-trinh", "8 khóa đào tạo"), ("danh-cho-ai", "Dành cho ai"), ("cach-to-chuc", "Hình thức và quy trình"), ("kinh-nghiem", "Kinh nghiệm chuyên gia sáng lập"), ("hoi-dap", "Câu hỏi thường gặp")],
  ghost=("#chuong-trinh", "Xem danh mục khóa học", ""))}

<section class="section section--white" id="chuong-trinh" aria-labelledby="ct-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Danh mục khóa học</p><h2 id="ct-title">2 chương~trình, 8 khóa đào~tạo</h2>
    <p class="lead">Chương trình quản trị gồm 3 khóa; chương trình ứng dụng AI gồm 5 khóa. Mỗi khóa có trang riêng với giá trị, đối tượng và cách tổ chức.</p></div>
  <div class="filter" data-filter role="group" aria-label="Lọc theo chương trình">
    <button type="button" aria-pressed="true" data-value="all">Tất cả<span>8</span></button>
    <button type="button" aria-pressed="false" data-value="quan-tri">Quản trị<span>3</span></button>
    <button type="button" aria-pressed="false" data-value="ai">Ứng dụng AI<span>5</span></button>
  </div>
  <p class="visually-hidden" role="status" aria-live="polite" data-filter-status></p>
  <div class="programs">{pg}</div>
</div></section>

<section class="section" id="danh-cho-ai" aria-labelledby="dca-title"><div class="container split split--align">
  <div class="section-head"><div data-reveal><p class="eyebrow">Dành cho ai</p><h2 id="dca-title">Đội~ngũ dẫn~dắt doanh~nghiệp</h2></div>
    <figure class="pic split__img" style="aspect-ratio:1983/793" data-unveil>{pic_img("dao-tao-danh-cho-ai", "", 1600, 640, "(min-width:64em) 36rem, 100vw")}</figure></div>
  <div data-reveal style="--i:1"><ul class="check-list">{li(who_dt)}</ul></div>
</div>
<div class="container">{os_link(["G6"], "Đào tạo là công cụ <strong>G6 · Phát triển quản lý &amp; lãnh đạo</strong>, thuộc trụ Con người &amp; Lãnh đạo: đào tạo quản lý, lãnh đạo và AI; văn hóa và phong cách lãnh đạo; đội ngũ kế cận.")}</div></section>



<section class="section section--white" id="cach-to-chuc" aria-labelledby="tc-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Hình thức tổ chức</p><h2 id="tc-title">Tổ~chức theo nhu~cầu của doanh~nghiệp</h2></div>
  <ul class="formats" data-reveal>{"".join(f"<li><b>{t}</b> {d}</li>" for t, d in dt_formats)}</ul>
  <h3 class="sub-h" data-reveal>Quy~trình thiết~kế chương~trình</h3>
  <div class="steps steps--4"><div class="steps__track" aria-hidden="true"><i></i></div><ol>{steps_html(dt_steps)}</ol></div>
  <h3 class="sub-h" data-reveal style="margin-top:var(--sp-8)">Doanh nghiệp nhận được</h3>
  <ul class="deliver" data-reveal>{dt_deliver}</ul>
  <p class="note">Thời lượng tùy theo yêu cầu và nội dung chương trình.</p>
</div></section>

<section class="section" id="kinh-nghiem" aria-labelledby="kn-title"><div class="container split">
  <div class="section-head"><div data-reveal><p class="eyebrow">Chuyên gia sáng lập</p><h2 id="kn-title">Kinh~nghiệm của chuyên~gia sáng~lập</h2></div>
    <figure class="pic split__img split__img--portrait" data-unveil><img src="/assets/img/chan-dung-ban-lam-viec.webp" alt="Chuyên gia Ngô Phú Mạnh tại bàn làm việc (ảnh minh họa)" width="880" height="1100" loading="lazy"></figure></div>
  <div data-reveal style="--i:1">{founder_exp(False, "Chuyên gia sáng lập BGM có 20 năm kinh nghiệm trong quản trị nhân sự, đào tạo và phát triển tổ chức, trong đó 18 năm ở các vị trí quản lý tại doanh nghiệp, tập đoàn đa ngành quy mô từ 500 đến 24.000 nhân sự:")}</div>
</div></section>

<section class="section section--white" id="hoi-dap" aria-labelledby="faq-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Câu hỏi thường gặp</p><h2 id="faq-title">Câu hỏi về chương~trình đào~tạo</h2></div>
  <div class="faq" data-reveal style="--i:1">{faq_html(faqs_dt)}</div>
  <div class="cross" data-reveal><p>Xây dựng hệ thống đào tạo nội bộ thuộc dịch vụ Tư vấn quản trị.</p><a class="link-arrow" href="/tu-van-quan-tri/#nhan-luc">Xem Tư vấn quản trị {A}</a></div>
</div></section>

{consult("dt", "Thiết~kế chương~trình cho đội~ngũ của anh/chị", "Anh/chị cho biết đối tượng học viên và thay đổi doanh nghiệp mong đợi. BGM sẽ đề xuất chương trình phù hợp.", btn="Gửi yêu cầu đào tạo")}
</main>
'''
dt = page("Đào tạo quản lý, lãnh đạo và ứng dụng AI | BGM", "Chương trình đào tạo in-house cho doanh nghiệp: năng lực quản lý cấp trung, quản trị điều hành cho CEO và ứng dụng AI Agent theo từng vai trò.", dt_body, "dt", ("Đăng ký tư vấn", "#dang-ky"), "Gửi yêu cầu", path="/dao-tao/", crumbs=[("Đào tạo quản lý, lãnh đạo và AI", "/dao-tao/")], faqs=faqs_dt)

# =====================================================================
# TUYỂN DỤNG NHÂN SỰ CẤP CAO (noi-dung/tuyen-dung-cap-cao.md bản 2) — [CHỜ XÁC NHẬN GIẤY PHÉP DỊCH VỤ VIỆC LÀM]
# =====================================================================
when_td = ["Cần một vị trí quản lý then chốt nhưng đăng tuyển thông thường không đủ ứng viên phù hợp.",
           "Doanh nghiệp mở đơn vị, chi nhánh hoặc ngành hàng mới và cần người quản lý ngay từ đầu.",
           "Cần thay thế người đương nhiệm mà chưa thể công bố rộng rãi (tuyển kín).",
           "Vừa tái cấu trúc, có vị trí mới trên sơ đồ tổ chức nhưng chưa rõ chân dung người phù hợp.",
           "Ban điều hành không đủ thời gian tự sàng lọc và đánh giá ứng viên qua nhiều vòng."]
how_td = [("Nhìn vị trí từ góc nhìn tổ chức", "Trước khi tìm ứng viên, BGM cùng doanh nghiệp làm rõ vị trí nằm ở đâu trong cơ cấu, chịu trách nhiệm gì, quyền hạn đến đâu và được đánh giá bằng chỉ số nào. Cách làm này dựa trên năng lực tư vấn quản trị của BGM."),
          ("Đánh giá theo năng lực, không chỉ theo hồ sơ", "Ứng viên được đánh giá theo khung năng lực đã thống nhất cho vị trí: năng lực quản lý, chuyên môn và mức phù hợp với văn hóa doanh nghiệp."),
          ("Doanh nghiệp là người quyết định", "BGM giới thiệu ứng viên kèm nhận xét; quyết định tuyển dụng thuộc về doanh nghiệp."),
          ("Bảo mật hai phía", "Thông tin vị trí, đặc biệt vị trí tuyển kín, được giữ kín. Hồ sơ ứng viên chỉ gửi cho doanh nghiệp khi ứng viên đồng ý, theo Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15.")]
td_how = "".join(f'<li class="mini-rule" data-reveal style="--i:{i}"><h3>{t}</h3><p>{b}</p></li>' for i, (t, b) in enumerate(how_td))
td_steps = [("Tiếp nhận yêu cầu", "Trao đổi bối cảnh doanh nghiệp, lý do tuyển và kỳ vọng với vị trí."),
            ("Phân tích vị trí và chân dung ứng viên", "Cùng doanh nghiệp thống nhất trách nhiệm, quyền hạn, chỉ số đánh giá, năng lực cần có và khung đãi ngộ."),
            ("Tìm kiếm và tiếp cận", "Tìm ứng viên phù hợp và tiếp cận một cách kín đáo."),
            ("Sàng lọc và đánh giá", "Phỏng vấn, đánh giá năng lực theo chân dung đã thống nhất."),
            ("Giới thiệu danh sách ngắn", "Gửi doanh nghiệp hồ sơ ứng viên kèm nhận xét (khi ứng viên đồng ý)."),
            ("Hỗ trợ phỏng vấn và nhận việc", "Phối hợp lịch phỏng vấn, hỗ trợ trao đổi điều kiện, theo dõi giai đoạn đầu ứng viên nhận việc.")]
levels = [("Quản lý cấp trung", "Trưởng, phó phòng, quản lý bộ phận"), ("Quản lý cấp cao", "Giám đốc khối, giám đốc chức năng, giám đốc chi nhánh"), ("Ban điều hành", "Các vị trí trong Ban giám đốc")]
funcs = ["Nhân sự (HRM, HRD)", "Tài chính – kế toán", "Kinh doanh và phát triển thị trường", "Vận hành, sản xuất và chất lượng", "Công nghệ và dữ liệu", "Pháp chế"]
faqs_td = [("BGM tìm kiếm những cấp bậc nào?", "Từ quản lý cấp trung (trưởng, phó phòng, quản lý bộ phận) trở lên, gồm quản lý cấp cao và Ban điều hành."),
           ("BGM có nhận tuyển kín để thay thế người đương nhiệm không?", f"Có. Thông tin vị trí chỉ chia sẻ với ứng viên ở mức cần thiết và theo thống nhất với doanh nghiệp. {todo('XÁC NHẬN')}"),
           ("Thời gian giới thiệu danh sách ứng viên là bao lâu?", "Tùy vị trí và thị trường nhân lực. BGM thống nhất mốc thời gian với doanh nghiệp sau bước phân tích vị trí."),
           ("Chi phí được tính như thế nào?", "Theo vị trí và phạm vi tìm kiếm, ghi rõ trong hợp đồng."),
           ("BGM có thu phí ứng viên không?", "Không. Chi phí dịch vụ do doanh nghiệp chi trả theo hợp đồng.")]
combo_td = [("Tư vấn quản trị", "Khi vị trí cần tuyển chưa được mô tả rõ, Tư vấn quản trị hỗ trợ thiết kế cơ cấu, chức năng nhiệm vụ và khung năng lực trước khi tuyển.", "/tu-van-quan-tri/", "Xem Tư vấn quản trị", ""),
            ("Đào tạo", "Khi quản lý mới cần nhanh chóng đảm nhận vai trò, chương trình Năng lực quản lý cấp trung hỗ trợ giao việc, dẫn dắt đội ngũ và quản trị hiệu suất.", "/dao-tao/", "Xem Đào tạo", "")]
notice = f'''<div class="notice" role="note"><div class="container">{I["alert"]}<p><strong>[CHỜ XÁC NHẬN GIẤY PHÉP DỊCH VỤ VIỆC LÀM]</strong> Trang này chỉ đưa lên web khi CEO xác nhận BGM có Giấy phép hoạt động dịch vụ việc làm (số, ngày cấp, nơi cấp) theo Luật Việc làm 74/2025/QH15 và Nghị định 352/2025/NĐ-CP. Bản đầu chưa đăng tin việc làm cho ứng viên.</p></div></div>'''

td_body = f'''
<main id="noi-dung" tabindex="-1">
{page_hero("Tuyển dụng nhân sự cấp cao", "Tuyển~dụng nhân~sự~cấp~cao cho~doanh~nghiệp",
  "Ở vị trí quản lý, người phù hợp có thể nâng hiệu quả của cả bộ phận; lựa chọn chưa phù hợp khiến doanh nghiệp tốn thời gian và bỏ lỡ cơ hội. BGM tìm kiếm và giới thiệu ứng viên quản lý cấp trung trở lên, phù hợp với chiến lược, mô hình quản trị và văn hóa của doanh nghiệp.",
  "Gửi yêu cầu tuyển dụng", [("goi-dich-vu", "2 nhóm vị trí"), ("khi-nao", "Khi nào nên dùng"), ("cach-lam", "Cách BGM làm"), ("vi-tri", "Nhóm vị trí"), ("quy-trinh", "Quy trình"), ("hoi-dap", "Câu hỏi thường gặp")])}

{pkg_section("td", "2 nhóm vị~trí BGM tìm~kiếm", "Cách làm giống nhau ở nguyên tắc, khác nhau ở mức độ phân tích vị trí và yêu cầu bảo mật.")}

<section class="section section--white" id="khi-nao" aria-labelledby="kn2-title"><div class="container split split--align">
  <div class="section-head"><div data-reveal><p class="eyebrow">Khi nào doanh nghiệp nên dùng</p><h2 id="kn2-title">Các trường~hợp nên sử~dụng dịch~vụ</h2></div>
    <figure class="pic split__img" style="aspect-ratio:1774/887" data-unveil>{pic_img("tuyen-dung-khi-nao", "", 1600, 800, "(min-width:64em) 36rem, 100vw")}</figure></div>
  <ul class="check-list" data-reveal style="--i:1">{li(when_td)}</ul>
</div></section>

<section class="section" id="cach-lam" aria-labelledby="cl-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Cách BGM làm việc</p><h2 id="cl-title">Hiểu vị~trí trước~khi tìm~người</h2></div>
  <ul class="mini-rules mini-rules--2">{td_how}</ul>
  {os_link(["G7", "G3", "G5"], "Tuyển dụng nhân sự cấp cao là công cụ <strong>G7</strong>, thuộc trụ Con người &amp; Lãnh đạo. Vị trí cần tuyển được làm rõ cùng các công cụ G3 (cơ cấu, chức năng nhiệm vụ) và G5 (năng lực, đãi ngộ).")}
</div></section>

<section class="section section--white" id="vi-tri" aria-labelledby="vt-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Nhóm vị trí</p><h2 id="vt-title">Các vị~trí BGM nhận tìm~kiếm</h2></div>
  <div class="role-cols">
    <div data-reveal><h3 class="sub-h">Theo cấp bậc</h3><ul class="roles roles--1">{"".join(f"<li>{t}<span>{s}</span></li>" for t, s in levels)}</ul></div>
    <div data-reveal style="--i:1"><h3 class="sub-h">Theo chức năng {todo("XÁC NHẬN", "danh sách")}</h3><ul class="roles roles--2">{"".join(f"<li>{t}</li>" for t in funcs)}</ul></div>
  </div>
</div></section>

<section class="section" id="quy-trinh" aria-labelledby="qt-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Quy trình</p><h2 id="qt-title">6 bước tìm và giới~thiệu ứng~viên</h2><p class="lead">{todo("XÁC NHẬN", "đúng cách làm thực tế")}</p></div>
  <div class="steps steps--6"><ol>{steps_html(td_steps)}</ol></div>
  <div class="term" data-reveal style="margin-top:var(--sp-7)"><h3>Điều khoản dịch vụ</h3><p>Phí dịch vụ, điều kiện thanh toán và chính sách thay thế ứng viên (nếu có) được thống nhất trong hợp đồng theo từng vị trí. {todo("XÁC NHẬN", "web cũ có “thanh toán sau 15 ngày”, “bảo hành thay thế” — chỉ đăng khi xác nhận")}</p></div>
</div></section>

<section class="section section--white" aria-labelledby="kh-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Kết hợp với Tư vấn quản trị và Đào tạo</p><h2 id="kh-title">Phối~hợp với Tư~vấn quản~trị và Đào~tạo</h2></div>
  <ul class="combos combos--2">{combo_html(combo_td)}</ul>
</div></section>

<section class="section" id="hoi-dap" aria-labelledby="faq-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Câu hỏi thường gặp</p><h2 id="faq-title">Câu hỏi về tuyển~dụng cấp~cao</h2></div>
  <div class="faq" data-reveal style="--i:1">{faq_html(faqs_td)}</div>
</div></section>

{consult("td", "Gửi yêu~cầu tìm~kiếm nhân~sự cấp~cao", "Anh/chị mô tả vị trí và bối cảnh. BGM sẽ liên hệ để cùng phân tích vị trí trước khi bắt đầu tìm kiếm.", variant="recruit", btn="Gửi yêu cầu")}
</main>
'''
td = page("Tuyển dụng nhân sự cấp cao, headhunt quản lý | BGM", "BGM tìm kiếm quản lý cấp trung, cấp cao cho doanh nghiệp: phân tích vị trí từ góc nhìn tổ chức, đánh giá theo năng lực, bảo mật thông tin hai phía.", td_body, "td", ("Gửi yêu cầu", "#dang-ky"), path="/tuyen-dung-cap-cao/", crumbs=[("Tuyển dụng nhân sự cấp cao", "/tuyen-dung-cap-cao/")], faqs=faqs_td) if SHOW_RECRUIT else ""

# =====================================================================
# GIẢI PHÁP AI (noi-dung/giai-phap-ai.md bản 2)
# =====================================================================
prob_ai = ["Mỗi nhân viên dùng một công cụ AI riêng, doanh nghiệp chưa đánh giá được hiệu quả chung.",
           "Đầu tư phần mềm nhưng dữ liệu, quy trình và phần mềm cũ chưa kết nối.",
           "Không rõ dữ liệu nào được đưa vào công cụ AI, ai duyệt kết quả AI tạo ra.",
           "Lãnh đạo muốn ứng dụng AI nhưng chưa biết chọn bài toán nào trước."]
view_ai = [("Quản trị trước, công cụ sau", "Khi quy trình chưa rõ và trách nhiệm còn chồng chéo, AI chỉ khiến sai sót lặp lại nhanh hơn. Vì vậy, BGM xem xét bài toán AI cùng với cơ cấu, quy trình và người phụ trách."),
           ("Thử nghiệm trong phạm vi hẹp, có đo lường", "Chọn một số nghiệp vụ có giá trị rõ, thử nghiệm trong phạm vi kiểm soát và đo kết quả trước khi mở rộng."),
           ("Con người phê duyệt tại các điểm quyết định", "AI xử lý phần việc lặp lại; quyết định quan trọng do người có trách nhiệm phê duyệt.")]
aiv = "".join(f'<li class="mini-rule" data-reveal style="--i:{i}"><h3>{t}</h3><p>{b}</p></li>' for i, (t, b) in enumerate(view_ai))
ai_groups = [
 ("Chiến lược và lộ trình AI (Audit &amp; Roadmap)", "Khảo sát hiện trạng, đánh giá mức sẵn sàng của doanh nghiệp, tìm cơ hội ứng dụng, chọn nghiệp vụ ưu tiên và lập lộ trình khớp với chiến lược, nguồn lực.",
  ["Báo cáo AI Business Audit", "Bản đồ cơ hội ứng dụng AI", "Danh sách bài toán (use case) ưu tiên", "AI Business Roadmap"]),
 ("AI Agent và tự động hóa quy trình", "Thiết kế AI Agent theo từng chức năng, tự động hóa những công việc phù hợp và kết nối AI với phần mềm, dữ liệu, quy trình đang dùng.",
  ["Thiết kế kiến trúc AI và luồng công việc", "AI Agent, AI Automation", "Bản thử nghiệm (MVP), tài liệu hướng dẫn, tiêu chí nghiệm thu"]),
 ("Hệ thống AI cho kinh doanh và quản trị", "Sắp xếp quy trình, tài liệu, chính sách và dữ liệu thành kho tri thức tra cứu được, có phân quyền; dashboard giúp lãnh đạo theo dõi kinh doanh, marketing, bán hàng, tài chính, nhân sự và vận hành từ dữ liệu sẵn có.",
  ["Dashboard, kho tri thức hoặc ứng dụng nghiệp vụ", "MVP, tài liệu hướng dẫn, tiêu chí nghiệm thu"]),
]
AI_SUB = ["audit-lo-trinh-ai", "ai-agent-tu-dong-hoa", "dashboard-kho-tri-thuc"]
aig = "".join(f'<article class="ai-group" data-reveal style="--i:{i}"><h3>{t}</h3><p>{b}</p><p class="ai-group__out">Đầu ra</p><ul aria-label="Đầu ra">{"".join(f"<li>{o}</li>" for o in outs)}</ul><div class="scope__more">{sub_links("ai", [AI_SUB[i]])}</div></article>' for i, (t, b, outs) in enumerate(ai_groups))
ai_steps = [("AI Business Audit", "Tìm hiểu mục tiêu, quy trình, dữ liệu, công cụ hiện có và những việc có thể ứng dụng AI."),
            ("AI Business Roadmap", "Chọn bài toán ưu tiên, đề xuất lộ trình 30–90 ngày tùy điều kiện, dự kiến nguồn lực, chi phí và tiêu chí đánh giá."),
            ("Thiết kế giải pháp", "Kiến trúc AI, luồng công việc, AI Agent, tự động hóa, kho tri thức hoặc dashboard theo bài toán đã chọn."),
            ("Xây dựng và thử nghiệm MVP", "Chạy trong phạm vi kiểm soát; đánh giá chất lượng đầu ra, thời gian xử lý, độ ổn định, bảo mật và hiệu quả thực tế."),
            ("Chuyển giao và mở rộng", "Hướng dẫn vận hành, bàn giao tài liệu, phân công người quản lý và đề xuất mở rộng khi giải pháp đạt yêu cầu.")]
safe_ai = ["Không đưa dữ liệu định danh, dữ liệu nhạy cảm của nhân sự và khách hàng vào công cụ AI công cộng.",
           "Phân quyền truy cập dữ liệu và kho tri thức theo vai trò.",
           "Ghi nhận ai duyệt kết quả AI ở các điểm quyết định.",
           "Tuân thủ Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP (hiệu lực 01/01/2026)."]
faqs_ai = [("Thiết kế giải pháp AI khác gì việc chọn một công cụ AI?", "Chọn công cụ là bước cuối. BGM bắt đầu từ bài toán kinh doanh, phân tích nghiệp vụ và dữ liệu, rồi thiết kế cả luồng công việc, AI Agent, tự động hóa và cách tích hợp, có kiểm thử, phân quyền và tiêu chí nghiệm thu."),
           ("Doanh nghiệp chưa có nhiều dữ liệu có làm được không?", "Bước AI Business Audit đánh giá dữ liệu, quy trình và công cụ đang có để chọn bài toán khả thi trước, sau đó mới lập lộ trình."),
           ("Chi phí nền tảng và API được tính như thế nào?", "Chi phí này được tách riêng với chi phí triển khai để doanh nghiệp theo dõi và tự kiểm soát."),
           ("Có cần gửi dữ liệu nội bộ khi trao đổi ban đầu không?", "Không. Buổi đầu chỉ cần mô tả bài toán và quy trình. Vui lòng không gửi dữ liệu nhạy cảm qua biểu mẫu hoặc email."),
           ("Nên làm việc với BGM, AIBIZ hay AIHR?", f"Bài toán gắn với quản trị và nhiều bộ phận: bắt đầu với BGM. Nhu cầu triển khai AI cho marketing, bán hàng, vận hành đã rõ: tham khảo AIBIZ. Bài toán tập trung ở phòng nhân sự: tham khảo AIHR. {todo('XÁC NHẬN', 'cách phân vai')}")]
ai_courses = [("AI For CEO", "Chiến lược ứng dụng AI và AI Agent cho doanh nghiệp SME"), ("AI cho nhà quản lý", "Giao việc và giám sát AI Agent trong phòng ban"),
              ("AI HR Thực chiến", "Xây dựng và vận hành đội AI Agent cho phòng nhân sự"), ("AI cho Marketing", "Triển khai và tối ưu chiến dịch với AI Agent"),
              ("AI cho Sales", "Quản lý cơ hội bán hàng và chăm sóc khách hàng với AI Agent")]
aic = "".join(f'<a href="{course_href(c)}"><span><b>{c}</b> – {s}</span>{A}</a>' for c, s in ai_courses)

ai_body = f'''
<main id="noi-dung" tabindex="-1">
{page_hero("Giải pháp AI", "Ứng~dụng AI bắt~đầu từ bài~toán kinh~doanh",
  "AI giúp doanh nghiệp mở rộng năng lực mà không cần tăng tương ứng quy mô bộ máy. Tuy nhiên, AI chỉ tạo hiệu quả khi gắn với một bài toán cụ thể, có dữ liệu, quy trình, người chịu trách nhiệm và tiêu chí đo kết quả. BGM hỗ trợ doanh nghiệp triển khai theo trình tự đó.",
  "Gửi yêu cầu tư vấn", [("goi-dich-vu", "3 gói giải pháp AI"), ("van-de", "Vấn đề thường gặp"), ("cach-nhin", "Cách BGM nhìn AI"), ("dich-vu", "3 nhóm dịch vụ"), ("quy-trinh", "Quy trình"), ("he-sinh-thai", "AIBIZ và AIHR"), ("hoi-dap", "Câu hỏi thường gặp")])}

{pkg_section("ai", "3 gói giải~pháp AI", "Doanh nghiệp chưa có định hướng nên bắt đầu từ AI Business Audit; doanh nghiệp đã rõ bài toán có thể đi thẳng vào gói triển khai.")}

<section class="section section--white" id="van-de" aria-labelledby="vd-title"><div class="container split split--align">
  <div class="section-head"><div data-reveal><p class="eyebrow">Vấn đề thường gặp</p><h2 id="vd-title">Vấn đề doanh~nghiệp thường gặp khi ứng~dụng AI</h2></div>
    <figure class="pic split__img" style="aspect-ratio:2000/667" data-unveil>{pic_img("ai-van-de", "", 1600, 534, "(min-width:64em) 36rem, 100vw")}</figure></div>
  <ul class="check-list" data-reveal style="--i:1">{li(prob_ai, DOT)}</ul>
</div></section>

<section class="section" id="cach-nhin" aria-labelledby="cn-title"><div class="container">
  <div class="section-head section-head--wide" data-reveal><p class="eyebrow">Cách BGM nhìn AI</p><h2 id="cn-title">Quản~trị là điều~kiện để AI tạo hiệu~quả</h2></div>
  <ul class="mini-rules">{aiv}</ul>
  <div class="conditions" data-reveal><h3>4 điều kiện để AI hiệu quả</h3><ul class="check-list check-list--2">{li(["Một bài toán kinh doanh hoặc nghiệp vụ cụ thể", "Dữ liệu và quy trình liên quan", "Người chịu trách nhiệm quản lý giải pháp", "Tiêu chí đo lường hiệu quả rõ ràng"])}</ul></div>
  {os_link(["G9", "G10"], "Giải pháp AI gồm 2 công cụ thuộc trụ Dữ liệu &amp; AI: <strong>G9 · Báo cáo quản trị &amp; dữ liệu</strong> và <strong>G10 · AI Agent &amp; quản trị AI</strong>. AI còn hỗ trợ trong cả 5 trụ và ở mọi giai đoạn: doanh nghiệp nhỏ dùng AI rộng và nhanh, doanh nghiệp lớn dùng AI sâu và có kiểm soát.")}
</div></section>

<section class="section section--white" id="dich-vu" aria-labelledby="dv-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Dịch vụ</p><h2 id="dv-title">3 nhóm dịch~vụ AI</h2>
    <p class="lead">{todo("XÁC NHẬN", "mô hình hợp đồng: BGM ký và triển khai, hay AIBIZ/AIHR ký phần triển khai (#24)")}</p></div>
  <div class="ai-groups">{aig}</div>
  <p class="note"><strong>Lĩnh vực ứng dụng:</strong> AI Marketing · AI Sales &amp; CRM · AI HR · OPC Business OS (mô hình vận hành tinh gọn cho chuyên gia và doanh nghiệp nhỏ). {todo("XÁC NHẬN", "có nêu OPC Business OS")}</p>
</div></section>

<section class="section" id="quy-trinh" aria-labelledby="qt-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Quy trình</p><h2 id="qt-title">5 bước, có điểm~quyết~định sau mỗi~bước</h2></div>
  <div class="steps"><div class="steps__track" aria-hidden="true"><i></i></div><ol>{steps_html(ai_steps)}</ol></div>
  <p class="note" style="margin-top:var(--sp-6)"><strong>Chi phí:</strong> báo giá theo nhu cầu, phạm vi và mức độ phức tạp. Chi phí triển khai được tách riêng khỏi chi phí sử dụng nền tảng, API và phần mềm bên ngoài để doanh nghiệp chủ động kiểm soát.</p>
</div></section>

<section class="section section--navy on-dark" id="he-sinh-thai" aria-labelledby="hst-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Hệ sinh thái BGM</p><h2 id="hst-title">2 đơn~vị chuyên~sâu trong hệ~sinh~thái</h2></div>
  <div class="eco">
    <article class="eco-card" data-reveal><span class="eco-card__host">aibiz.com.vn</span><h3>AI cho doanh nghiệp — AIBIZ</h3><p>Tư vấn và triển khai AI thành luồng công việc cho doanh nghiệp vừa và nhỏ: AI Business Audit, lộ trình 30–90 ngày, AI Agent và tự động hóa cho marketing, bán hàng, vận hành.</p><a class="link-arrow" href="https://aibiz.com.vn" target="_blank" rel="noopener">Đến AIBIZ {A}<span class="visually-hidden">(mở tab mới)</span></a></article>
    <article class="eco-card" data-reveal style="--i:1"><span class="eco-card__host">aihr.com.vn</span><h3>AI cho Phòng Nhân sự — AIHR</h3><p>Đào tạo và đồng hành để đội ngũ nhân sự tự thiết kế, xây dựng và quản trị AI Agent cho tuyển dụng, đào tạo, C&amp;B, KPI và báo cáo.</p><a class="link-arrow" href="https://www.aihr.com.vn" target="_blank" rel="noopener">Đến AIHR {A}<span class="visually-hidden">(mở tab mới)</span></a></article>
  </div>
</div></section>

<section class="section section--white" aria-labelledby="kh-title"><div class="container split">
  <div class="section-head" data-reveal><p class="eyebrow">Đào tạo AI cho đội ngũ</p><h2 id="kh-title">5 chương~trình ứng~dụng AI theo vai~trò</h2></div>
  <nav class="mini-links mini-links--1" aria-labelledby="kh-title" data-reveal style="--i:1">{aic}</nav>
</div></section>

<section class="section" aria-labelledby="at-title"><div class="container split">
  <div class="section-head" data-reveal><p class="eyebrow">An toàn dữ liệu</p><h2 id="at-title">An~toàn dữ~liệu khi dùng AI</h2></div>
  <ul class="check-list" data-reveal style="--i:1">{li(safe_ai)}</ul>
</div></section>

<section class="section section--white" id="hoi-dap" aria-labelledby="faq-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Câu hỏi thường gặp</p><h2 id="faq-title">Câu hỏi về giải~pháp AI</h2></div>
  <div class="faq" data-reveal style="--i:1">{faq_html(faqs_ai)}</div>
  <div class="cross" data-reveal><p>Khi quy trình và phân quyền chưa rõ, doanh nghiệp nên bắt đầu từ Tư vấn quản trị.</p><a class="link-arrow" href="/tu-van-quan-tri/">Bắt đầu từ Tư vấn quản trị {A}</a></div>
</div></section>

{consult("ai", "Chọn đúng bài~toán~AI đầu~tiên", "Anh/chị mô tả công việc đang tốn nhiều thời gian hoặc mục tiêu muốn đạt. BGM sẽ trao đổi để xác định bài toán nên làm trước.", btn="Gửi yêu cầu tư vấn")}
</main>
'''
ai = page("Giải pháp AI cho quản trị và kinh doanh SME | BGM", "BGM ứng dụng AI từ bài toán kinh doanh: AI Business Audit, lộ trình, AI Agent và tự động hóa, dashboard, kho tri thức; kết nối AIBIZ và AIHR chuyên sâu.", ai_body, "ai", ("Đăng ký tư vấn", "#dang-ky"), "Gửi yêu cầu", path="/giai-phap-ai/", crumbs=[("Giải pháp AI", "/giai-phap-ai/")], faqs=faqs_ai)

exec(open(os.path.join(HERE, "dich_vu_con.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "trang_moi.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "pages_them.py"), encoding="utf-8").read())
