# Trang bổ sung cho web thật + xuất file. Chạy bên trong build.py (exec), dùng chung biến của build.py.
# Giới thiệu: theo _review/noi-dung/gioi-thieu.md bản 3. Bỏ phần còn chờ dữ kiện CEO
# (năm thành lập, thông tin pháp lý, chức danh tại BGM, cam kết bảo hành).
import datetime, shutil

# =====================================================================
# GIỚI THIỆU
# =====================================================================
fields_text = "tư vấn quản trị, đào tạo quản lý, lãnh đạo và AI, " + ("tuyển dụng nhân sự cấp cao " if SHOW_RECRUIT else "") + "và giải pháp AI"
who = [("Có hệ thống, bài bản", "Nhìn doanh nghiệp như một tổng thể và dùng các phương pháp quản trị phổ biến."),
       ("Vừa sức", "Chọn phần phù hợp với sức khỏe, nguồn lực và giai đoạn phát triển của từng doanh nghiệp."),
       ("Bền vững", "Xây nền tảng cùng đội ngũ và bàn giao để doanh nghiệp tự vận hành."),
       ("AI hiệu quả", "Dùng AI cho bài toán cụ thể và đo bằng kết quả vận hành.")]
who_html = "".join(f'<li class="mini-rule" data-reveal style="--i:{i}"><h3>{t}</h3><p>{b}</p></li>' for i, (t, b) in enumerate(who))
values = [("Thực tiễn và hiệu quả", "Giải pháp xuất phát từ thực tế vận hành của doanh nghiệp, triển khai được và đo được kết quả."),
          ("Tư duy hệ thống", "Xem xét doanh nghiệp như một tổng thể, bảo đảm chiến lược, tổ chức, quy trình, con người và công nghệ thống nhất với nhau."),
          ("AI phục vụ bài toán kinh doanh", "AI được dùng khi giải quyết một bài toán cụ thể, có dữ liệu, có người chịu trách nhiệm và có tiêu chí đo lường."),
          ("Đồng hành cùng doanh nghiệp", "Không dừng ở khuyến nghị. Tùy phạm vi, BGM cùng đội ngũ doanh nghiệp triển khai, điều chỉnh và hoàn thiện."),
          ("Chuyên nghiệp và tận tâm", "Làm việc có trách nhiệm, giữ đạo đức nghề nghiệp và tôn trọng thông tin của doanh nghiệp.")]
val_html = "".join(f'<li class="principle" data-reveal style="--i:{i}"><b aria-hidden="true">{i+1}</b><h3><span class="visually-hidden">{i+1}. </span>{t}</h3><p>{b}</p></li>' for i, (t, b) in enumerate(values))
commits = [("shield", "Bảo mật thông tin", "Thông tin về hoạt động, dữ liệu và dự án của doanh nghiệp chỉ dùng cho công việc đã thống nhất và không chia sẻ cho bên thứ ba, đặc biệt là đối thủ cạnh tranh."),
           ("ruler", "Lấy hiệu quả vận hành làm thước đo", "Mọi giải pháp tư vấn, đào tạo" + (", tuyển dụng" if SHOW_RECRUIT else "") + " và AI đều hướng tới nâng cao hiệu quả vận hành và tăng trưởng của doanh nghiệp."),
           ("eye", "Hiểu trước khi đề xuất", "BGM tìm hiểu đặc thù ngành nghề, mô hình kinh doanh và thực trạng vận hành trước khi đưa ra phương án."),
           ("transfer", "Chuyển giao đầy đủ", "Bàn giao phương pháp, công cụ, tài liệu và hướng dẫn đội ngũ thực hành để doanh nghiệp tự vận hành sau dự án."),
           ("target", "Giải pháp triển khai được", "Chương trình tư vấn và đào tạo được thiết kế theo tư duy hệ thống, bám sát thực tế và giải quyết trực tiếp bài toán kinh doanh.")]
com_html = "".join(f'<li class="rule" data-reveal style="--i:{i}">{I[ic]}<h3>{t}</h3><p>{b}</p></li>' for i, (ic, t, b) in enumerate(commits))
expertise = ["Tư vấn chiến lược, mô hình tổ chức và tái cấu trúc doanh nghiệp.",
             "Thiết kế hệ thống quản trị hiệu suất: BSC/KPI, OKR, lương 3P.",
             "Kiến trúc giải pháp AI cho doanh nghiệp: AI Agent, AI Automation.",
             "Ứng dụng AI vào quản trị con người và vận hành.",
             "Chuyển đổi số và quản trị thay đổi: ERP, CRM, HRM.",
             "Đào tạo năng lực điều hành và AI cho CEO, nhà quản lý."]
education = ["Thạc sỹ Quản trị kinh doanh.",
             "Cử nhân Luật Kinh tế.",
             "Cử nhân Sư phạm."]
edu_html = "".join(f"<li>{C}<span>{x}</span></li>" for x in education)
exp_html = "".join(f"<li>{C}<span>{x}</span></li>" for x in expertise)

gt_body = f'''
<main id="noi-dung" tabindex="-1">
{page_hero("Giới thiệu", "Về~BGM",
  f"BGM Management &amp; AI Consulting làm việc ở {N} lĩnh vực: {fields_text} cho doanh nghiệp. Chúng tôi làm việc với chủ doanh nghiệp và đội ngũ quản lý để xây hệ thống quản trị vững, phát triển năng lực đội ngũ" + (", tìm đúng người cho vị trí then chốt" if SHOW_RECRUIT else "") + " và đưa AI vào công việc một cách có kiểm soát.",
  "Đăng ký tư vấn", [("bgm-la-ai", "BGM là ai"), ("vi-sao", "Vì sao BGM ra đời"), ("tam-nhin", "Tầm nhìn và sứ mệnh"), ("gia-tri", "Giá trị cốt lõi"),
                     ("cam-ket", "Cam kết"), ("chuyen-gia", "Chuyên gia sáng lập"), ("he-sinh-thai", "Hệ sinh thái")])}

<section class="section section--white" id="bgm-la-ai" aria-labelledby="la-title"><div class="container">
  <div class="split la-split"><div class="section-head" data-reveal><p class="eyebrow">BGM là ai</p><h2 id="la-title">Đơn~vị tư~vấn quản~trị và AI cho doanh~nghiệp</h2></div>
    <div data-reveal style="--i:1"><p class="lead">BGM là viết tắt của <strong>Business Growth Model</strong>, mô hình tăng trưởng doanh nghiệp. Tên gọi nói lên điều BGM theo đuổi: giúp doanh nghiệp xây nền tảng quản trị vững từ bên trong, có hệ thống nhưng vừa với sức khỏe của từng doanh nghiệp, và đưa AI vào quản trị để tạo hiệu quả thật.</p>
    <p class="lead" style="margin-top:var(--sp-4)">Cách làm của BGM gồm 4 điểm:</p></div></div>
  <ul class="mini-rules mini-rules--2">{who_html}</ul>
</div></section>

<section class="section" id="vi-sao" aria-labelledby="vs-title"><div class="container split split--fill">
  <div class="section-head"><div data-reveal><p class="eyebrow">Vì sao BGM ra đời</p><h2 id="vs-title">Khi doanh~nghiệp lớn nhanh hơn bộ~máy</h2></div>
    <figure class="pic split__img split__img--wide" data-unveil>{pic_img("vi-sao-ra-doi", "", 1600, 800, "(min-width:64em) 36rem, 100vw")}</figure></div>
  <div data-reveal style="--i:1">
    <p class="lead">Nhiều doanh nghiệp vừa và nhỏ tăng trưởng nhờ sự nhạy bén và sức làm việc của người chủ. Đến một quy mô nhất định, cách vận hành ấy chạm giới hạn: quyết định tập trung ở một người, phối hợp giữa các phòng ban chưa thông suốt, quản lý giỏi chuyên môn nhưng thiếu công cụ điều hành đội ngũ.</p>
    <p class="lead" style="margin-top:var(--sp-4)">Các mô hình quản trị của tập đoàn lớn có sẵn, nhưng hiếm khi vừa với nguồn lực của doanh nghiệp vừa và nhỏ. Một giải pháp thành công ở tập đoàn chưa chắc phù hợp với doanh nghiệp đang tăng trưởng.</p>
    <p class="lead" style="margin-top:var(--sp-4)">BGM được thành lập để làm điều ở giữa: mang phương pháp quản trị bài bản vào doanh nghiệp, chọn phần vừa sức, triển khai cùng đội ngũ và bàn giao để doanh nghiệp tự vận hành.</p>
  </div>
</div></section>

<section class="section section--navy on-dark" id="tam-nhin" aria-labelledby="tn-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Tầm nhìn và sứ mệnh</p><h2 id="tn-title">Điều BGM hướng~tới</h2></div>
  <div class="vision">
    <article data-reveal><h3>Tầm nhìn</h3><p>Trở thành người đồng hành tin cậy của chủ doanh nghiệp Việt Nam trong việc xây dựng hệ thống vận hành hiệu quả, nâng cao năng lực tổ chức và tăng trưởng bền vững trong kỷ nguyên AI.</p></article>
    <article data-reveal style="--i:1"><h3>Sứ mệnh</h3><p>Đồng hành cùng doanh nghiệp Việt Nam chuẩn hóa hệ thống quản trị, phát triển đội ngũ và ứng dụng AI vào vận hành, quản trị nhân sự, marketing và bán hàng, để nâng cao hiệu suất, phát huy năng lực con người và tạo ra tăng trưởng thực chất.</p></article>
  </div>
</div></section>

<section class="section section--white" id="gia-tri" aria-labelledby="gt-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Giá trị cốt lõi</p><h2 id="gt-title">5 giá~trị BGM theo~đuổi</h2></div>
  <ol class="principles principles--5">{val_html}</ol>
</div></section>

<section class="section" id="phuong-phap" aria-labelledby="pp-title"><div class="container">
  <div class="section-head section-head--split">
    <div data-reveal><p class="eyebrow">Phương pháp làm việc</p><h2 id="pp-title">Một phương~pháp cho cả {N} lĩnh~vực</h2></div>
    <p class="lead" data-reveal style="--i:1">BGM-OS là phương pháp quản trị do BGM phát triển, dựa trên kinh nghiệm của chuyên gia sáng lập. Phương pháp gồm bước khám sức khỏe doanh nghiệp, 5 trụ quản trị và 10 công cụ, triển khai theo giai đoạn phát triển.</p>
  </div>
  <p data-reveal><a class="btn btn--primary" href="{OS_PAGE}">Tìm hiểu BGM-OS {A}</a></p>
</div></section>

<section class="section section--white" id="cam-ket" aria-labelledby="ck-title"><div class="container split split--fill">
  <div class="section-head"><div data-reveal><p class="eyebrow">Cam kết cách làm</p><h2 id="ck-title">BGM cam~kết với doanh~nghiệp</h2></div>
    <figure class="pic split__img split__img--square" data-unveil>{pic_img("cam-ket-vuong", "", 1024, 1024, "(min-width:64em) 36rem, 100vw")}</figure></div>
  <ul class="rules">{com_html}</ul>
</div></section>

<section class="section" id="chuyen-gia" aria-labelledby="cg-title"><div class="container">
  <div class="founder">
    <figure class="founder__photo" data-reveal data-desktop-photo><img src="{PHOTO}" alt="Chân dung chuyên gia Ngô Phú Mạnh (ảnh minh họa)" width="880" height="1100" loading="lazy"></figure>
    <div data-reveal style="--i:1">
      <p class="eyebrow">Chuyên gia sáng lập</p>
      <div class="founder-id"><div class="founder-id__img"><img src="{PHOTO}" alt="" width="88" height="88" loading="lazy"></div>
        <div><h2 id="cg-title">Ngô~Phú~Mạnh</h2><p class="founder__role">Chuyên gia Tư vấn Quản trị · AI Architect</p></div></div>
      <p class="lead">Ngô Phú Mạnh là chuyên gia tư vấn quản trị doanh nghiệp, đồng thời là AI Architect, với 20 năm kinh nghiệm thực chiến. Ông tiếp cận bài toán doanh nghiệp từ góc nhìn của người từng trực tiếp quản lý và điều hành, kết nối chiến lược, tổ chức và vận hành với ứng dụng AI.</p>
      <h3 class="sub-h" style="margin-top:var(--sp-6)">Lĩnh vực chuyên môn</h3>
      <ul class="expertise">{exp_html}</ul>
      <h3 class="sub-h" style="margin-top:var(--sp-6)">Học vấn</h3>
      <ul class="expertise">{edu_html}</ul>
      {FOUNDER_EXP}
      <p style="margin-top:var(--sp-5)"><a class="link-arrow" href="https://ngophumanh.com" target="_blank" rel="noopener">Xem hồ sơ đầy đủ tại ngophumanh.com {A}<span class="visually-hidden">(mở tab mới)</span></a></p>
    </div>
  </div>
</div></section>

<section class="section section--white" id="he-sinh-thai" aria-labelledby="hst-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Hệ sinh thái BGM · AIBIZ · AIHR</p><h2 id="hst-title">Một hệ~sinh~thái cho quản~trị, kinh~doanh và nhân~sự</h2>
    <p class="lead">BGM là công ty mẹ. 2 đơn vị chuyên sâu tập trung vào ứng dụng AI cho từng nhóm bài toán.</p></div>
  <ul class="eco-lines">{eco_html}</ul>
</div></section>

{consult("khac", "Bắt~đầu bằng một buổi trao~đổi", "Anh/chị chia sẻ mục tiêu và điều đang cản trở doanh nghiệp. BGM sẽ cùng xác định nên bắt đầu từ đâu.")}
</main>
'''
page("Giới thiệu BGM Management &amp; AI Consulting", "Tầm nhìn, giá trị cốt lõi, phương pháp BGM-OS và chuyên gia sáng lập của BGM, đơn vị tư vấn quản trị, đào tạo quản lý và giải pháp AI.",
     gt_body, "gt", path=GT_PAGE, crumbs=[("Giới thiệu", GT_PAGE)])

# =====================================================================
# CHÍNH SÁCH BẢO MẬT (bản nháp của BGM; cần luật sư rà soát và tên pháp lý trước ngày ra mắt)
# =====================================================================
UPDATED = "18/12/2026"
ga_text = ("Website dùng Google Analytics 4 để thống kê lượt truy cập ở dạng tổng hợp (trang được xem, nguồn truy cập, loại thiết bị). Công cụ này dùng cookie của Google. Anh/chị có thể chặn cookie trong cài đặt trình duyệt."
           if GA_ID else "Website hiện không dùng cookie quảng cáo hay công cụ theo dõi hành vi người dùng.")
cs_body = f'''
<main id="noi-dung" tabindex="-1">
<section class="page-hero page-hero--stub"><div class="container">
  <nav class="breadcrumb" aria-label="Đường dẫn"><ol><li><a href="/">Trang chủ</a></li><li><span aria-current="page">Chính sách bảo mật</span></li></ol></nav>
  <p class="eyebrow">Chính sách bảo mật</p>
  <h1>Chính~sách bảo~mật thông~tin</h1>
  <p class="lead">Cách BGM thu thập, sử dụng và bảo vệ thông tin anh/chị cung cấp qua website bgm.com.vn.</p>
</div></section>
<section class="section section--white"><div class="container"><article class="prose">
  <p class="updated">Cập nhật ngày {UPDATED}</p>
  <h2>1. Phạm vi áp dụng</h2>
  <p>Chính sách này áp dụng cho website bgm.com.vn và thông tin anh/chị gửi cho {LEGAL_NAME} (thương hiệu {ORG_NAME.replace("&", "&amp;")}, địa chỉ {ADDRESS}; sau đây gọi là “BGM”) qua biểu mẫu đăng ký, email, Zalo hoặc điện thoại. Chính sách được xây dựng theo Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP.</p>
  <h2>2. Thông tin BGM thu thập</h2>
  <ul>
    <li>Thông tin anh/chị tự điền vào biểu mẫu: họ và tên, chức danh, tên công ty, quy mô nhân sự, số điện thoại/Zalo, email, lĩnh vực quan tâm và nội dung cần trao đổi.</li>
    <li>Thông tin kỹ thuật đi kèm khi gửi biểu mẫu: trang gửi biểu mẫu, nguồn truy cập (ví dụ tham số UTM của đường dẫn quảng cáo, trang giới thiệu) và thời điểm gửi.</li>
  </ul>
  <p>BGM không yêu cầu và đề nghị anh/chị không gửi dữ liệu cá nhân nhạy cảm, dữ liệu nội bộ của doanh nghiệp hoặc dữ liệu của người khác qua biểu mẫu.</p>
  <h2>3. Mục đích sử dụng</h2>
  <ul>
    <li>Liên hệ lại để trao đổi theo yêu cầu anh/chị đã gửi.</li>
    <li>Chuẩn bị đề xuất phạm vi công việc và báo giá khi anh/chị có nhu cầu.</li>
    <li>Thống kê nội bộ về nguồn đăng ký để cải thiện website.</li>
  </ul>
  <p>BGM không bán, không cho thuê và không chia sẻ thông tin của anh/chị cho bên thứ ba vì mục đích quảng cáo.</p>
  <h2>4. Cơ sở xử lý: sự đồng ý của anh/chị</h2>
  <p>BGM chỉ xử lý thông tin trong biểu mẫu khi anh/chị tích ô đồng ý trước khi gửi. Anh/chị có thể rút lại sự đồng ý bất cứ lúc nào bằng cách gửi email tới <a href="mailto:{EMAIL}">{EMAIL}</a>. Việc rút lại không ảnh hưởng tới việc xử lý đã thực hiện trước đó.</p>
  <h2>5. Nơi lưu trữ và đơn vị cung cấp dịch vụ</h2>
  <p>Khi anh/chị bấm gửi, biểu mẫu chuyển thông tin tới một ứng dụng Google Apps Script do BGM quản lý. Ứng dụng này ghi thông tin vào Google Sheets và gửi email báo vào hộp thư Gmail của BGM. Đây là dịch vụ của Google LLC; máy chủ có thể đặt ngoài lãnh thổ Việt Nam. Nếu biểu mẫu chưa gửi được, website không tự gửi thông tin đi đâu khác; anh/chị có thể tự sao chép thông tin đã điền để gửi qua Zalo, email hoặc gọi điện. Tin nhắn, email và cuộc gọi anh/chị chủ động gửi được lưu trên dịch vụ tương ứng theo chính sách riêng của nhà cung cấp dịch vụ đó.</p>
  <p>Website được lưu trữ trên GitHub Pages (GitHub, Inc.) và dùng phông chữ từ Google Fonts; khi tải trang, trình duyệt của anh/chị kết nối tới các dịch vụ này theo cách thông thường của mọi website.</p>
  <p>Chỉ người được BGM giao nhiệm vụ liên hệ khách hàng mới được truy cập thông tin đăng ký.</p>
  <h2>6. Thời gian lưu trữ</h2>
  <p>BGM lưu thông tin đăng ký trong tối đa 24 tháng kể từ lần trao đổi gần nhất, hoặc ngắn hơn nếu anh/chị yêu cầu xóa. Thông tin liên quan đến hợp đồng đã ký được lưu theo thời hạn pháp luật về kế toán, thuế quy định.</p>
  <h2>7. Quyền của anh/chị</h2>
  <p>Theo Luật Bảo vệ dữ liệu cá nhân, anh/chị có quyền:</p>
  <ul>
    <li>được biết về việc xử lý thông tin của mình;</li>
    <li>đồng ý hoặc rút lại sự đồng ý;</li>
    <li>xem, chỉnh sửa hoặc yêu cầu cung cấp lại thông tin của mình;</li>
    <li>yêu cầu xóa, hạn chế xử lý hoặc phản đối việc xử lý thông tin;</li>
    <li>khiếu nại, tố cáo hoặc khởi kiện theo quy định của pháp luật.</li>
  </ul>
  <p>Để thực hiện các quyền trên, anh/chị gửi yêu cầu tới <a href="mailto:{EMAIL}">{EMAIL}</a>. BGM phản hồi trong thời hạn pháp luật quy định.</p>
  <h2>8. Bảo vệ thông tin</h2>
  <p>Website dùng kết nối mã hóa HTTPS. Biểu mẫu có cơ chế chống gửi tự động. Quyền truy cập Google Sheets và hộp thư nhận đăng ký được giới hạn và bảo vệ bằng xác thực 2 bước.</p>
  <h2>9. Cookie và công cụ thống kê</h2>
  <p>{ga_text}</p>
  <h2>10. Liên kết tới website khác</h2>
  <p>Website có liên kết tới aibiz.com.vn, aihr.com.vn, ngophumanh.com và Zalo. Các website này có chính sách bảo mật riêng.</p>
  <h2>11. Liên hệ</h2>
  <p>Mọi câu hỏi về chính sách này, anh/chị vui lòng gửi email tới <a href="mailto:{EMAIL}">{EMAIL}</a> hoặc gọi hotline <a href="tel:{TEL}">{PHONE}</a>.</p>
  <h2>12. Thay đổi chính sách</h2>
  <p>BGM có thể cập nhật chính sách này. Bản mới có hiệu lực từ ngày đăng trên trang này; ngày cập nhật ghi ở đầu trang.</p>
</article></div></section>
</main>
'''
page("Chính sách bảo mật | BGM", "Cách BGM thu thập, sử dụng, lưu trữ và bảo vệ thông tin anh/chị gửi qua website bgm.com.vn; quyền của anh/chị theo Luật Bảo vệ dữ liệu cá nhân.",
     cs_body, "cs", cta=("Đăng ký tư vấn", "/#dang-ky"), path=CS_PAGE, crumbs=[("Chính sách bảo mật", CS_PAGE)])

# =====================================================================
# CẢM ƠN (sau khi gửi form) và 404
# =====================================================================
nexts = f'''<nav class="next-links" aria-label="Xem tiếp">
    <a href="{OS_PAGE}">Phương pháp BGM-OS<span>Khám trước, triển khai theo giai đoạn</span></a>
    <a href="/tu-van-quan-tri/">Tư vấn quản trị<span>Bài bản, vừa với sức khỏe doanh nghiệp</span></a>
    <a href="/giai-phap-ai/">Giải pháp AI<span>Bắt đầu từ bài toán kinh doanh</span></a>
  </nav>'''
ty_body = f'''
<main id="noi-dung" tabindex="-1">
<section class="page-hero page-hero--stub page-hero--center"><div class="container">
  <p class="eyebrow">Đã nhận đăng ký</p>
  <h1>Cảm~ơn anh/chị đã liên~hệ BGM</h1>
  <p class="lead">BGM đã nhận thông tin và sẽ liên hệ lại qua số điện thoại hoặc Zalo anh/chị để lại. Nếu cần trao đổi sớm, anh/chị có thể nhắn Zalo hoặc gọi hotline <span class="nw">{PHONE}</span>.</p>
  <div class="hero-actions"><a class="btn btn--primary" href="{ZALO}" target="_blank" rel="noopener">{I["chat"]} Nhắn Zalo</a><a class="btn btn--ghost" href="/">Về trang chủ</a></div>
  {nexts}
</div></section>
</main>
'''
page("Cảm ơn anh/chị đã đăng ký | BGM", "BGM đã nhận thông tin đăng ký và sẽ liên hệ lại.", ty_body, "", cta=("Nhắn Zalo", ZALO), bar="Nhắn Zalo",
     path=THANKS, noindex=True)

nf_body = f'''
<main id="noi-dung" tabindex="-1">
<section class="page-hero page-hero--stub page-hero--center"><div class="container">
  <p class="eyebrow">Lỗi 404</p>
  <h1>Không tìm~thấy trang</h1>
  <p class="lead">Trang anh/chị tìm có thể đã đổi địa chỉ hoặc không còn. Anh/chị có thể về trang chủ hoặc xem các nội dung dưới đây.</p>
  <div class="hero-actions"><a class="btn btn--primary" href="/">Về trang chủ {A}</a><a class="btn btn--ghost" href="/#dang-ky">Đăng ký tư vấn</a></div>
  {nexts}
</div></section>
</main>
'''
page("Không tìm thấy trang | BGM", "Trang không tồn tại.", nf_body, "", cta=("Đăng ký tư vấn", "/#dang-ky"), path="/404.html", noindex=True)

# Giữ các cụm tên riêng đi liền một dòng (chỉ sửa chữ hiển thị trong <body>,
# không đụng thẻ, thuộc tính, <script>, <style>).
_CUM = [
    ("BGM-OS", "BGM-&#8288;OS"),   # dấu nối từ vô hình: không ngắt sau gạch nối
    ("Việt Hưng", "Việt&nbsp;Hưng"),
    ("Tư vấn Quản trị BGM", "Tư&nbsp;vấn Quản&nbsp;trị BGM"),
    ("Việt Nam", "Việt&nbsp;Nam"),
    ("Hà Nội", "Hà&nbsp;Nội"),
    ("Ngô Phú Mạnh", "Ngô&nbsp;Phú&nbsp;Mạnh"),
    ("098 342 3822", "098&nbsp;342&nbsp;3822"),
    ("BGM Việt&nbsp;Nam", "BGM&nbsp;Việt&nbsp;Nam"),
    ("AI Automation", "AI&nbsp;Automation"),
    ("AI Agent", "AI&nbsp;Agent"),
    ("AI Architect", "AI&nbsp;Architect"),
    ("lương 3P", "lương&nbsp;3P"),
]
_TACH = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<textarea\b.*?</textarea>|<[^>]+>)', re.S | re.I)
def giu_cum(html):
    i = html.find("<body")
    if i < 0: return html
    dau, than = html[:i], html[i:]
    phan = _TACH.split(than)
    for k in range(0, len(phan), 2):
        for a, b in _CUM:
            if a in phan[k]: phan[k] = phan[k].replace(a, b)
    return dau + "".join(phan)

# =====================================================================
# XUẤT FILE
# =====================================================================
def target(path):
    if path.endswith(".html"): return os.path.join(OUT, path.lstrip("/"))
    return os.path.join(OUT, path.strip("/"), "index.html") if path.strip("/") else os.path.join(OUT, "index.html")

for path, html in [(pth, h) for pth, h, _ in PAGES]:
    if 'id="dang-ky"' not in html:
        # Trang không có form: liên kết "Liên hệ" trỏ về form ở trang chủ
        depth_pre = "" if path in ("/", "/404.html") else "../" * (path.strip("/").count("/") + 1)
        html = html.replace('href="#dang-ky"', 'href="%s#dang-ky"' % (depth_pre or "./"))
    if path == "/404.html":
        # 404 có thể được trả ở mọi độ sâu → dùng đường dẫn tuyệt đối từ gốc tên miền
        html = re.sub(r'(\s(?:href|src))="\./', r'\1="/', html)
        html = re.sub(r'(\s(?:href|src))="(?!https?:|mailto:|tel:|#|/)([^"]+)"', r'\1="/\2"', html)
        html = re.sub(r'srcset="([^"]*)"', lambda m: 'srcset="%s"' % ", ".join(("/" + x if not x.startswith("/") else x) for x in m.group(1).split(", ")), html)
    html = giu_cum(html)
    t = target(path); os.makedirs(os.path.dirname(t), exist_ok=True)
    open(t, "w", encoding="utf-8", newline="\n").write(html)
    print("wrote", os.path.relpath(t, OUT), len(html))

# Gỡ trang của mục đang ẩn (nếu còn từ lần build trước)
for flag, d in [(SHOW_RECRUIT, "tuyen-dung-cap-cao"), (SHOW_NEWS, "tin-tuc")]:
    if not flag and os.path.isdir(os.path.join(OUT, d)): shutil.rmtree(os.path.join(OUT, d)); print("removed", d)

os.makedirs(os.path.join(OUT, "assets", "css"), exist_ok=True); os.makedirs(os.path.join(OUT, "assets", "js"), exist_ok=True)
open(os.path.join(OUT, "assets", "css", "bgm.css"), "w", encoding="utf-8", newline="\n").write(CSS)
open(os.path.join(OUT, "assets", "js", "bgm.js"), "w", encoding="utf-8", newline="\n").write(JSRC)
shutil.copyfile(os.path.join(OUT, "assets", "brand", "favicon.ico"), os.path.join(OUT, "favicon.ico"))

today = datetime.date.today().isoformat()
urls = "".join(f"  <url><loc>{SITE}{pth}</loc><lastmod>{LASTMOD.get(pth, today)}</lastmod></url>\n" for pth, _, sm in sorted(PAGES, key=lambda x: x[0].startswith(BLOG_PAGE)) if sm)
open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
robots = (f"User-agent: *\nAllow: /\nDisallow: /cam-on/\n\nSitemap: {SITE}/sitemap.xml\n" if LAUNCH
          else "# Web đang chạy thử: chặn lập chỉ mục cho tới ngày ra mắt (LAUNCH = True trong _src/partials.py)\nUser-agent: *\nDisallow: /\n")
open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8", newline="\n").write(robots)
# llms.txt: mô tả ngắn cho trợ lý AI, chỉ dùng thông tin đã có trên web (không thêm tuyên bố mới)
import html as _h
def _md(s): return _h.unescape(re.sub(r"<[^>]+>", "", s)).replace("~", " ")
svc_lines = "".join(f"- [{name}]({SITE}{href}): {_md(PAGE_META[href][1])}\n" + "".join(
    f"  - [{lb}]({SITE}{sub_href(k, sl)}): {_md(PAGE_META[sub_href(k, sl)][1])}\n" for sl, lb, _ in SUBNAV.get(k, []) if sub_href(k, sl) in PAGE_META)
    for k, name, _, href in FIELDS)
llms = f"""# {ORG_NAME} (BGM)

> {_md(PAGE_META["/"][1])}

Pháp nhân: {LEGAL_NAME}. Thương hiệu: BGM (viết tắt của Business Growth Model, mô hình tăng trưởng doanh nghiệp), định vị Management & AI Consulting.
Khách hàng: chủ doanh nghiệp và đội ngũ quản lý tại Việt Nam.
Cách làm: mỗi dự án bắt đầu bằng bước khám sức khỏe doanh nghiệp; giải pháp được chọn theo giai đoạn phát triển (phương pháp BGM-OS).

## Lĩnh vực
{svc_lines}
## Phương pháp
- [Phương pháp BGM-OS]({SITE}{OS_PAGE}): {_md(PAGE_META[OS_PAGE][1])}

{BLOG_LLMS}## Về BGM
- [Giới thiệu]({SITE}{GT_PAGE}): tầm nhìn, giá trị cốt lõi và chuyên gia sáng lập Ngô Phú Mạnh (https://ngophumanh.com).
- Đơn vị trong hệ sinh thái: AIBIZ (https://aibiz.com.vn), AIHR (https://www.aihr.com.vn).

## Liên hệ
- Địa chỉ: {ADDRESS}
- Hotline / Zalo: {PHONE}
- Email: {EMAIL}
- [Trang liên hệ]({SITE}{LH_PAGE}): hotline, Zalo, email, bản đồ khu vực và biểu mẫu.
- [Câu hỏi thường gặp]({SITE}{FAQ_PAGE}): cách làm việc, chi phí, bảo mật thông tin và từng mảng dịch vụ.
- [Tài nguyên]({SITE}{TN_PAGE}): bảng kiểm, biểu mẫu, công cụ quản trị nhận qua biểu mẫu.
- Đăng ký tư vấn: {SITE}/#dang-ky
- Chi phí: báo giá theo nhu cầu và phạm vi; web không công bố bảng giá.
"""
open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8", newline="\n").write(llms)

cname = os.path.join(OUT, "CNAME")
if LAUNCH: open(cname, "w", encoding="utf-8", newline="\n").write("bgm.com.vn\n")
elif os.path.exists(cname): os.remove(cname)
if LAUNCH and not FORM_ENDPOINT:
    print("CẢNH BÁO: LAUNCH = True nhưng FORM_ENDPOINT trống, form trên web chưa gửi được tới BGM (chỉ hiện khung gửi qua Zalo/email).")
print("sitemap:", sum(1 for _, _, sm in PAGES if sm), "trang · LAUNCH =", LAUNCH, "· RECRUIT =", SHOW_RECRUIT, "· FORM =", bool(FORM_ENDPOINT))
