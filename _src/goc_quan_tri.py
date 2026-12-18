# Góc quản trị (blog). Chạy bên trong build.py (exec), dùng chung biến của build.py và partials.py.
# Mỗi bài là một file .md trong _src/goc-quan-tri/ (đầu file là phần khai báo giữa hai dòng ---).
# Cách viết bài: xem _src/goc-quan-tri/HUONG-DAN.md
import datetime as _dt, html as _html, json as _json, math as _math, shutil as _shutil, unicodedata as _ud

BLOG_DIR = os.path.join(HERE, "goc-quan-tri")
# Chuyên mục: (mã trong đường dẫn lọc, tên hiển thị). Thêm/bớt chuyên mục ở đây.
BLOG_CATS = [("quan-tri-nhan-su", "Quản trị nhân sự"), ("luong-3p-kpi", "Lương 3P & KPI"), ("dao-tao-lanh-dao", "Đào tạo lãnh đạo"),
             ("ai-cho-doanh-nghiep", "AI cho doanh nghiệp"), ("tai-cau-truc-to-chuc", "Tái cấu trúc tổ chức")]
CAT_BY_NAME = {n.lower(): (k, n) for k, n in BLOG_CATS}
# Ảnh bìa mặc định của từng chuyên mục (assets/img/<tên>-800.webp và -1600.webp).
# Bài không ghi "anh:" thì dùng ảnh của chuyên mục.
CAT_IMG = {"quan-tri-nhan-su": ("bai-viet-quan-tri-nhan-su", "Cán bộ nhân sự trao đổi với hai nhân viên trong văn phòng (ảnh minh họa)"),
           "luong-3p-kpi": ("bai-viet-luong-3p-kpi", "Hai lãnh đạo doanh nghiệp cùng xem bảng biểu đồ tại bàn họp (ảnh minh họa)"),
           "dao-tao-lanh-dao": ("bai-viet-dao-tao-lanh-dao", "Chuyên gia đứng lớp đào tạo cho đội ngũ quản lý (ảnh minh họa)"),
           "ai-cho-doanh-nghiep": ("bai-viet-ai-cho-doanh-nghiep", "Nhóm 4 người cùng làm việc quanh máy tính xách tay (ảnh minh họa)"),
           "tai-cau-truc-to-chuc": ("bai-viet-tai-cau-truc-to-chuc", "Ban lãnh đạo sắp xếp thẻ ghi chú trên bảng trắng trong buổi họp (ảnh minh họa)")}
FAQ_HEADING = "câu hỏi thường gặp"
AUTHOR = {"name": "Ngô Phú Mạnh", "role": "Chuyên gia Tư vấn Quản trị · AI Architect",
          "bio": "Chuyên gia sáng lập BGM, 20 năm kinh nghiệm trong quản trị nhân sự, đào tạo và phát triển tổ chức, trong đó 18 năm ở các vị trí quản lý tại doanh nghiệp, tập đoàn đa ngành."}
PERSON_LD = {"@type": "Person", "@id": SITE + "/#ngo-phu-manh", "name": AUTHOR["name"], "jobTitle": "Chuyên gia Tư vấn Quản trị, AI Architect",
             "url": SITE + GT_PAGE + "#chuyen-gia", "image": SITE + PHOTO, "sameAs": ["https://ngophumanh.com"], "worksFor": {"@id": SITE + "/#org"},
             "knowsAbout": ["Tư vấn chiến lược, mô hình tổ chức và tái cấu trúc doanh nghiệp", "Thiết kế hệ thống quản trị hiệu suất: BSC/KPI, OKR, lương 3P", "Kiến trúc giải pháp AI cho doanh nghiệp: AI Agent, AI Automation", "Ứng dụng AI vào quản trị con người và vận hành", "Chuyển đổi số và quản trị thay đổi: ERP, Sale, CRM, HRM", "Đào tạo năng lực điều hành và AI cho CEO, nhà quản lý"]}

def slugify(t):
    t = _ud.normalize("NFD", t.replace("đ", "d").replace("Đ", "D"))
    t = "".join(c for c in t if _ud.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")

def vn_date(iso):
    y, m, d = iso.split("-"); return f"{d}/{m}/{y}"

def _inline(t):
    """Chữ trong một dòng Markdown → HTML: **đậm**, *nghiêng*, [chữ](liên kết)."""
    t = _html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    def link(m):
        txt, url = m.group(1), m.group(2).replace('"', "%22")
        ext = url.startswith("http") and "bgm.com.vn" not in url
        return f'<a href="{url}"' + (' target="_blank" rel="noopener"' if ext else "") + f">{txt}</a>"
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)

def md_to_html(md):
    """Markdown rút gọn: ## mục, ### mục con, đoạn văn, danh sách - và 1., trích dẫn >, dòng bắt đầu bằng < giữ nguyên HTML.
    Trả về (html, danh sách mục ## để làm mục lục)."""
    out, toc, buf, lst = [], [], [], None
    def flush():
        nonlocal buf, lst
        if buf: out.append("<p>" + _inline(" ".join(buf)) + "</p>"); buf = []
        if lst: out.append(f"<{lst[0]}>" + "".join(f"<li>{_inline(x)}</li>" for x in lst[1]) + f"</{lst[0]}>"); lst = None
    for raw in md.splitlines():
        line = raw.strip()
        if not line: flush(); continue
        if line.startswith("<"): flush(); out.append(line); continue
        m = re.match(r"^(#{2,3})\s+(.*)$", line)
        if m:
            flush(); text = m.group(2).strip(); sid = slugify(text)
            if len(m.group(1)) == 2: toc.append((sid, text)); out.append(f'<h2 id="{sid}">{_inline(text)}</h2>')
            else: out.append(f'<h3 id="{sid}">{_inline(text)}</h3>')
            continue
        m = re.match(r"^(?:[-*]|(\d+)\.)\s+(.*)$", line)
        if m:
            if buf: flush()
            kind = "ol" if m.group(1) else "ul"
            if not lst or lst[0] != kind: flush(); lst = (kind, [])
            lst[1].append(m.group(2)); continue
        if line.startswith(">"):
            flush(); out.append('<blockquote class="post-quote"><p>' + _inline(line.lstrip("> ").strip()) + "</p></blockquote>"); continue
        if lst: flush()
        buf.append(line)
    flush()
    return "\n".join(out), toc

def parse_post(fname):
    src = open(os.path.join(BLOG_DIR, fname), encoding="utf-8").read().replace("\r\n", "\n")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", src, re.S)
    if not m: raise SystemExit(f"Bài {fname}: thiếu phần khai báo giữa hai dòng --- ở đầu file.")
    meta, key = {}, None
    for line in m.group(1).splitlines():
        if re.match(r"^\s+-\s+", line) and key: meta.setdefault(key, []).append(line.split("-", 1)[1].strip()); continue
        mm = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if mm: key = mm.group(1); meta[key] = mm.group(2).strip() if mm.group(2).strip() else []
    for k in ("tieu_de", "mo_ta", "chuyen_muc", "ngay_dang"):
        if not meta.get(k): raise SystemExit(f"Bài {fname}: thiếu mục {k}.")
    cat = CAT_BY_NAME.get(meta["chuyen_muc"].lower())
    if not cat: raise SystemExit(f"Bài {fname}: chuyên mục '{meta['chuyen_muc']}' không có trong danh sách: " + ", ".join(n for _, n in BLOG_CATS))
    for k in ("ngay_dang", "ngay_cap_nhat"):
        if meta.get(k):
            try: _dt.date.fromisoformat(meta[k])
            except ValueError: raise SystemExit(f"Bài {fname}: {k} phải viết dạng 2026-12-18.")
    body = m.group(2)
    # Tách phần hỏi đáp cuối bài: "## Câu hỏi thường gặp" rồi từng "### câu hỏi" + đoạn trả lời
    faqs, parts = [], re.split(r"(?im)^##\s+" + re.escape(FAQ_HEADING) + r"\s*$", body, maxsplit=1)
    if len(parts) == 2:
        body = parts[0]
        for q in re.split(r"(?m)^###\s+", parts[1])[1:]:
            ql, _, ans = q.partition("\n")
            ans_html = " ".join(_inline(p.strip()) for p in ans.strip().split("\n") if p.strip())
            if ans_html: faqs.append((_inline(ql.strip()), ans_html))
    content, toc = md_to_html(body)
    if faqs: toc.append(("cau-hoi-thuong-gap", "Câu hỏi thường gặp"))
    words = len(re.sub(r"<[^>]+>", " ", content).split()) + sum(len(re.sub(r"<[^>]+>", " ", a).split()) for _, a in faqs)
    slug = meta.get("duong_dan") or slugify(os.path.splitext(fname)[0])
    return {"file": fname, "slug": slug, "path": f"{BLOG_PAGE}{slug}/", "title": meta["tieu_de"], "desc": meta["mo_ta"],
            "cat": cat, "date": meta["ngay_dang"], "updated": meta.get("ngay_cap_nhat") or meta["ngay_dang"],
            "img": meta.get("anh") or CAT_IMG.get(cat[0], ("", ""))[0],
            "img_alt": meta.get("anh_mo_ta") or ("" if meta.get("anh") else CAT_IMG.get(cat[0], ("", ""))[1]), "summary": meta.get("tom_tat") or [],
            "sample": str(meta.get("bai_mau", "")).lower() in ("co", "có", "true", "1"), "content": content, "toc": toc,
            "faqs": faqs, "words": words, "minutes": max(1, _math.ceil(words / 200)),
            # Đường dẫn cũ (khi đổi tên bài): build tạo trang chuyển hướng để link cũ không gãy
            "old": [x.strip() for x in str(meta.get("duong_dan_cu") or "").split(",") if x.strip()]}

def post_img(p, sizes, lazy=True):
    """Ảnh bìa: "ten-anh" = assets/img/ten-anh-800.webp và -1600.webp; hoặc đường dẫn một file ảnh."""
    if not p["img"]: return ""
    alt = _html.escape(p["img_alt"])
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    if "/" in p["img"] or "." in p["img"]:
        return f'<img src="{p["img"]}" alt="{alt}" width="1600" height="900"{load}>'
    return pic_img(p["img"], alt, *_img_size(p["img"]), sizes, lazy=lazy)

def _img_size(name):
    """Kích thước thật của assets/img/<name>-1600.webp (ảnh bìa bài viết thường là 16:9 = 1600x900)."""
    f = os.path.join(HERE, "..", "assets", "img", f"{name}-1600.webp")
    try:
        from PIL import Image
        with Image.open(f) as im: return im.size
    except Exception:
        return (1600, 900) if name.startswith("bai-viet-") else (1600, 1067)

def post_img_url(p):
    if not p["img"]: return None
    return (SITE + (p["img"] if p["img"].startswith("/") else "/" + p["img"]), 1600, 900) if ("/" in p["img"] or "." in p["img"]) \
        else (f"{SITE}/assets/img/{p['img']}-1600.webp", *_img_size(p["img"]))

POSTS = sorted((parse_post(f) for f in os.listdir(BLOG_DIR) if f.endswith(".md") and f != "HUONG-DAN.md" and not f.startswith("_")),
               key=lambda p: (p["date"], p["title"]), reverse=True) if SHOW_BLOG and os.path.isdir(BLOG_DIR) else []
_seen = {}
for _p in POSTS:
    if _p["slug"] in _seen: raise SystemExit(f"2 bài trùng đường dẫn '{_p['slug']}': {_seen[_p['slug']]} và {_p['file']}")
    _seen[_p["slug"]] = _p["file"]
_redirects = {}  # đường dẫn cũ -> bài
for _p in POSTS:
    for _o in _p["old"]:
        if _o in _seen or _o in _redirects: raise SystemExit(f"Đường dẫn cũ '{_o}' trong {_p['file']} trùng với một bài khác")
        _redirects[_o] = _p
_seen.update({k: v["file"] for k, v in _redirects.items()})
PUBLIC_POSTS = [p for p in POSTS if not p["sample"]]  # bài mẫu không vào sitemap, RSS, llms.txt

SAMPLE_TAG = '<span class="post-tag">Bài mẫu</span>'
def post_card(p, i=0, h="h3"):
    thumb = f'<div class="news-card__thumb post-card__thumb">{post_img(p, "(min-width:48em) 33vw, 100vw")}</div>' if p["img"] else ""
    return (f'<article class="news-card post-card" data-group="{p["cat"][0]}" data-reveal style="--i:{i % 3}">{thumb}'
            f'<div class="news-card__body"><span class="news-card__meta">{_html.escape(p["cat"][1])}{" " + SAMPLE_TAG if p["sample"] else ""}</span>'
            f'<{h}><a href="{p["path"]}">{_html.escape(p["title"])}</a></{h}><p class="post-card__sum">{_html.escape(p["desc"])}</p>'
            f'<p class="post-card__date"><time datetime="{p["date"]}">{vn_date(p["date"])}</time> · {p["minutes"]} phút đọc</p></div></article>')

# ---------------------------------------------------------------------------------------------
# Khối "Bài viết mới" trên trang chủ (3 bài mới nhất)
# ---------------------------------------------------------------------------------------------
BLOG_HOME_HTML = f'''<section class="section section--white" id="bai-viet-moi" aria-labelledby="bvm-title"><div class="container">
  <div class="section-head section-head--split">
    <div data-reveal><p class="eyebrow">{BLOG_NAME}</p><h2 id="bvm-title">Bài viết mới</h2></div>
    <p data-reveal style="--i:1"><a class="link-arrow" href="{BLOG_PAGE}">Xem tất cả bài viết {A}</a></p>
  </div>
  <div class="news-grid">{"".join(post_card(p, i) for i, p in enumerate(POSTS[:3]))}</div>
</div></section>''' if POSTS else ""

if SHOW_BLOG:
    # -----------------------------------------------------------------------------------------
    # Trang danh sách /goc-quan-tri/
    # -----------------------------------------------------------------------------------------
    counts = {k: sum(1 for p in POSTS if p["cat"][0] == k) for k, _ in BLOG_CATS}
    filt = '<button type="button" aria-pressed="true" data-value="all">Tất cả<span>%d</span></button>' % len(POSTS) + "".join(
        f'<button type="button" aria-pressed="false" data-value="{k}">{_html.escape(n)}<span>{counts[k]}</span></button>' for k, n in BLOG_CATS)
    cards = "".join(post_card(p, i, "h2") for i, p in enumerate(POSTS)) or '<p class="post-empty">Bài viết đầu tiên đang được chuẩn bị.</p>'
    list_url = SITE + BLOG_PAGE
    list_ld = [ORG_LD, {"@type": "Blog", "@id": list_url + "#blog", "name": f"{BLOG_NAME} – BGM", "url": list_url, "inLanguage": "vi",
               "description": "Bài viết về quản trị nhân sự, lương 3P và KPI, đào tạo lãnh đạo, AI cho doanh nghiệp và tái cấu trúc tổ chức.",
               "publisher": {"@id": SITE + "/#org"},
               "blogPost": [{"@type": "Article", "headline": p["title"], "url": SITE + p["path"], "datePublished": p["date"]} for p in PUBLIC_POSTS]}]
    list_body = f'''
<main id="noi-dung" tabindex="-1">
<section class="page-hero page-hero--stub"><div class="container">
  <nav class="breadcrumb" aria-label="Đường dẫn"><ol><li><a href="/">Trang chủ</a></li><li><span aria-current="page">{BLOG_NAME}</span></li></ol></nav>
  <p class="eyebrow">{BLOG_NAME}</p>
  <h1>Kiến~thức quản~trị cho doanh~nghiệp</h1>
  <p class="lead">Kiến thức quản trị cho lãnh đạo, quản lý và người làm nhân sự, từ doanh nghiệp đang tăng trưởng đến tập đoàn. Chuyên gia sáng lập BGM viết về quản trị nhân sự, lương 3P và KPI, đào tạo lãnh đạo, AI cho doanh nghiệp và tái cấu trúc tổ chức, mỗi bài đi thẳng vào cách làm.</p>
</div></section>
<section class="section section--white"><div class="container">
  <div class="filter" data-filter role="group" aria-label="Lọc theo chuyên mục">{filt}</div>
  <p class="visually-hidden" role="status" aria-live="polite" data-filter-status data-noun="bài viết" data-empty="Chuyên mục này chưa có bài viết."></p>
  <div class="news-grid post-grid">{cards}</div>
  <p class="post-empty" data-blog-empty hidden>Chuyên mục này chưa có bài viết. Anh/chị xem các chuyên mục khác hoặc quay lại sau.</p>
</div></section>
{consult("kham", heading="Bắt~đầu bằng một lần khám sức~khỏe doanh~nghiệp", sub="Khám theo 5 trụ của BGM-OS để biết doanh nghiệp nên làm việc nào trước, việc nào để sau.")}
</main>
'''
    page(f"{BLOG_NAME}: kiến thức quản trị cho doanh nghiệp | BGM",
         "Kiến thức quản trị cho mọi doanh nghiệp: quản trị nhân sự, lương 3P và KPI, đào tạo lãnh đạo, AI cho doanh nghiệp và tái cấu trúc tổ chức, từ chuyên gia sáng lập BGM Ngô Phú Mạnh.",
         list_body, "gqt", path=BLOG_PAGE, crumbs=[(BLOG_NAME, BLOG_PAGE)], ld=list_ld,
         lastmod=max([p["updated"] for p in PUBLIC_POSTS], default=None))

    # -----------------------------------------------------------------------------------------
    # Trang bài viết /goc-quan-tri/<duong-dan>/
    # -----------------------------------------------------------------------------------------
    for p in POSTS:
        url = SITE + p["path"]
        toc = "".join(f'<li><a href="#{a}"><b>{i+1:02d}</b>{_inline(t)}</a></li>' for i, (a, t) in enumerate(p["toc"]))
        toc_html = f'<nav class="toc post-toc" aria-label="Mục lục bài viết"><h2>Mục lục</h2><ol>{toc}</ol></nav>' if toc else ""
        summary = (f'<aside class="post-summary" aria-labelledby="tt-{p["slug"]}"><h2 id="tt-{p["slug"]}">Tóm tắt nhanh</h2><ul>'
                   + "".join(f"<li>{C}<span>{_inline(x)}</span></li>" for x in p["summary"]) + "</ul></aside>") if p["summary"] else ""
        faq = (f'<section class="post-faq" aria-labelledby="cau-hoi-thuong-gap"><h2 id="cau-hoi-thuong-gap">Câu hỏi thường gặp</h2>'
               f'<div class="faq">{faq_html(p["faqs"])}</div></section>') if p["faqs"] else ""
        sample = ('<p class="post-sample">' + I["alert"] + '<span><strong>Bài mẫu</strong> để xem bố cục của Góc quản trị. Tác giả sẽ thay bằng bài viết thật; '
                  'bài mẫu không đưa vào sitemap và không cho công cụ tìm kiếm lập chỉ mục.</span></p>') if p["sample"] else ""
        updated = f' · Cập nhật <time datetime="{p["updated"]}">{vn_date(p["updated"])}</time>' if p["updated"] != p["date"] else ""
        cover = f'<figure class="post-cover">{post_img(p, "(min-width:64em) 46rem, 100vw", lazy=False)}</figure>' if p["img"] else ""
        rel = [q for q in POSTS if q is not p and q["cat"] == p["cat"]] + [q for q in POSTS if q is not p and q["cat"] != p["cat"]]
        related = (f'''<section class="section" aria-labelledby="lq-title"><div class="container">
  <div class="section-head section-head--split"><div data-reveal><p class="eyebrow">Đọc tiếp</p><h2 id="lq-title">Bài viết liên~quan</h2></div>
    <p data-reveal style="--i:1"><a class="link-arrow" href="{BLOG_PAGE}">Xem tất cả bài viết {A}</a></p></div>
  <div class="news-grid">{"".join(post_card(q, i) for i, q in enumerate(rel[:3]))}</div>
</div></section>''' if rel else f'''<section class="section" aria-labelledby="lq-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Đọc tiếp</p><h2 id="lq-title">Tìm hiểu cách BGM làm việc</h2></div>
  <nav class="next-links" aria-label="Xem tiếp">
    <a href="{OS_PAGE}">Phương pháp BGM-OS<span>Khám trước, triển khai theo giai đoạn</span></a>
    <a href="/tu-van-quan-tri/">Tư vấn quản trị<span>Bài bản, vừa với sức khỏe doanh nghiệp</span></a>
    <a href="/dao-tao/">Đào tạo<span>Quản lý, lãnh đạo và AI</span></a>
  </nav>
</div></section>''')
        author = f'''<aside class="post-author" aria-label="Tác giả">
  <img src="{PHOTO}" alt="" width="88" height="88" loading="lazy">
  <div><p class="post-author__name"><a href="{GT_PAGE}#chuyen-gia">{AUTHOR["name"]}</a></p><p class="post-author__role">{AUTHOR["role"]}</p>
  <p>{AUTHOR["bio"]}</p><p><a class="link-arrow" href="{GT_PAGE}#chuyen-gia">Xem giới thiệu chuyên gia {A}</a></p></div>
</aside>'''
        body = f'''
<main id="noi-dung" tabindex="-1">
<section class="page-hero page-hero--stub post-hero"><div class="container">
  <nav class="breadcrumb" aria-label="Đường dẫn"><ol><li><a href="/">Trang chủ</a></li><li><a href="{BLOG_PAGE}">{BLOG_NAME}</a></li><li><span aria-current="page">{_html.escape(p["title"])}</span></li></ol></nav>
  <p class="eyebrow">{_html.escape(p["cat"][1])}</p>
  <h1>{_html.escape(p["title"])}</h1>
  <p class="lead">{_html.escape(p["desc"])}</p>
  <p class="post-meta">Tác giả <a href="{GT_PAGE}#chuyen-gia">{AUTHOR["name"]}</a> · Đăng <time datetime="{p["date"]}">{vn_date(p["date"])}</time>{updated} · {p["minutes"]} phút đọc</p>
</div></section>
<section class="section section--white"><div class="container post-layout">
  <article class="prose post-body">
    {sample}{cover}{summary}
    {f'<details class="post-toc-m"><summary>Mục lục bài viết{I["plus"]}</summary><ol>{toc}</ol></details>' if toc else ""}
    {p["content"]}
    {faq}
    {author}
    <div class="post-cta"><p class="post-cta__t">Doanh nghiệp của anh/chị nên bắt đầu từ đâu?</p>
      <p>Buổi khám sức khỏe doanh nghiệp theo 5 trụ của BGM-OS cho biết việc nào nên làm trước, việc nào để sau.</p>
      <a class="btn btn--primary btn--wrap" href="#dang-ky" data-pick="kham">Đăng ký khám sức khỏe doanh nghiệp {A}</a></div>
  </article>
  <div class="post-side">{toc_html}</div>
</div></section>
{related}
{consult("kham", heading="Đăng~ký khám sức~khỏe doanh~nghiệp", sub="Anh/chị để lại thông tin, BGM sẽ liên hệ hẹn buổi khám theo 5 trụ của BGM-OS.")}
</main>
'''
        art = {"@type": "Article", "@id": url + "#bai-viet", "headline": p["title"], "description": p["desc"], "url": url,
               "mainEntityOfPage": url, "inLanguage": "vi", "articleSection": p["cat"][1], "datePublished": p["date"], "dateModified": p["updated"],
               "author": {"@id": SITE + "/#ngo-phu-manh"}, "publisher": {"@id": SITE + "/#org"},
               "wordCount": p["words"]}
        img = post_img_url(p)
        if img: art["image"] = img[0]
        meta_extra = (f'<meta property="article:published_time" content="{p["date"]}">\n<meta property="article:modified_time" content="{p["updated"]}">\n'
                      f'<meta property="article:section" content="{_html.escape(p["cat"][1])}">\n<meta property="article:author" content="{AUTHOR["name"]}">')
        page(_html.escape(p["title"]) + " | BGM", _html.escape(p["desc"]), body, "gqt", path=p["path"],
             crumbs=[(BLOG_NAME, BLOG_PAGE), (p["title"], p["path"])], faqs=p["faqs"], noindex=p["sample"],
             ld=[ORG_LD, PERSON_LD, art], og_type="article", og_image=img, extra_meta=meta_extra, lastmod=p["updated"])

    # Trang chuyển hướng cho đường dẫn cũ: không vào sitemap, không cho Google lập chỉ mục
    for _o, _p in _redirects.items():
        _rd = os.path.join(OUT, BLOG_PAGE.strip("/"), _o); os.makedirs(_rd, exist_ok=True)
        _t = _html.escape(_p["title"])
        open(os.path.join(_rd, "index.html"), "w", encoding="utf-8", newline="\n").write(f'''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><title>{_t} | BGM</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{_p["path"]}">
<meta http-equiv="refresh" content="0; url=../{_p["slug"]}/">
<script>location.replace("../{_p["slug"]}/"+location.hash)</script></head>
<body><p>Bài viết đã chuyển sang địa chỉ mới: <a href="../{_p["slug"]}/">{_t}</a></p></body></html>
''')
        print("redirect", BLOG_PAGE.strip("/") + "/" + _o, "->", _p["slug"])

    # -----------------------------------------------------------------------------------------
    # RSS, dọn thư mục bài đã xóa, dòng cho llms.txt
    # -----------------------------------------------------------------------------------------
    _bd = os.path.join(OUT, BLOG_PAGE.strip("/")); os.makedirs(_bd, exist_ok=True)
    for d in os.listdir(_bd):
        if os.path.isdir(os.path.join(_bd, d)) and d not in _seen and os.path.exists(os.path.join(_bd, d, "index.html")):
            _shutil.rmtree(os.path.join(_bd, d)); print("removed", BLOG_PAGE.strip("/") + "/" + d)
    def _rfc(iso): return _dt.datetime.fromisoformat(iso).replace(hour=8).strftime("%a, %d %b %Y %H:%M:%S +0700")
    items = "".join(f'''  <item>
    <title>{_html.escape(p["title"])}</title>
    <link>{SITE}{p["path"]}</link>
    <guid isPermaLink="true">{SITE}{p["path"]}</guid>
    <pubDate>{_rfc(p["date"])}</pubDate>
    <category>{_html.escape(p["cat"][1])}</category>
    <dc:creator>{AUTHOR["name"]}</dc:creator>
    <description>{_html.escape(p["desc"])}</description>
  </item>
''' for p in PUBLIC_POSTS[:20])
    open(os.path.join(_bd, "rss.xml"), "w", encoding="utf-8", newline="\n").write(f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:dc="http://purl.org/dc/elements/1.1/">
<channel>
  <title>{BLOG_NAME} – BGM</title>
  <link>{SITE}{BLOG_PAGE}</link>
  <atom:link href="{SITE}{BLOG_PAGE}rss.xml" rel="self" type="application/rss+xml"/>
  <description>Bài viết về quản trị nhân sự, lương 3P và KPI, đào tạo lãnh đạo, AI cho doanh nghiệp và tái cấu trúc tổ chức.</description>
  <language>vi</language>
{items}</channel>
</rss>
''')
    BLOG_LLMS = f"## {BLOG_NAME}\n- [{BLOG_NAME}]({SITE}{BLOG_PAGE}): bài viết của chuyên gia sáng lập về quản trị nhân sự, lương 3P và KPI, đào tạo lãnh đạo, AI cho doanh nghiệp, tái cấu trúc tổ chức.\n" + \
        "".join(f"- [{p['title']}]({SITE}{p['path']}): {p['desc']}\n" for p in PUBLIC_POSTS) + "\n"
else:
    BLOG_LLMS = ""
    if os.path.isdir(os.path.join(OUT, BLOG_PAGE.strip("/"))): _shutil.rmtree(os.path.join(OUT, BLOG_PAGE.strip("/"))); print("removed", BLOG_PAGE)
