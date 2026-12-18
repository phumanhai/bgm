# bgm.com.vn — BGM Management & AI Consulting

Web tĩnh nhiều trang chạy trên GitHub Pages. Không có máy chủ, cơ sở dữ liệu hay trang quản trị.

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `index.html`, `*/index.html`, `404.html` | Trang đã sinh. **Không sửa tay**: sửa ở `_src/` rồi build lại |
| `assets/css/bgm.css`, `assets/js/bgm.js` | CSS và JS (do build chép từ `_src/`) |
| `assets/brand/` | Logo, favicon, ảnh chia sẻ (bộ nhận diện chốt 11/12/2026) |
| `assets/img/` | Ảnh minh họa và chân dung chuyên gia sáng lập (xem Nguồn ảnh) |
| `sitemap.xml`, `robots.txt`, `CNAME` | Do build sinh theo cờ `LAUNCH` |
| `_src/` | Mã nguồn sinh trang. GitHub Pages không đăng thư mục bắt đầu bằng `_` |

Trong `_src/`:
- `partials.py`: **cấu hình** (mục CẤU HÌNH ở đầu file), header, footer, form, thẻ `<head>` (SEO, CSP).
- `build.py`: nội dung trang chủ, BGM-OS, Tư vấn quản trị, Đào tạo, Tuyển dụng cấp cao, Giải pháp AI.
- `pages_them.py`: Giới thiệu, Chính sách bảo mật, Cảm ơn, 404, và phần xuất file.
- `goc_quan_tri.py` và thư mục `goc-quan-tri/`: mục Góc quản trị (blog). Mỗi bài là một file `.md`; cách thêm bài ở `_src/goc-quan-tri/HUONG-DAN.md`.
- `bgm.css` (hệ thống thiết kế), `bgm-them.css` (bổ sung), `bgm.js`.
- `google-apps-script-bgm-leads.gs`: Apps Script nhận đăng ký (không đăng lên web).

## Build

```powershell
python _src/build.py
```

Cần Python 3.9 trở lên, không cần cài thư viện. Xem thử trên máy:

```powershell
python -m http.server 8080
```

rồi mở http://localhost:8080.

## Cấu hình (`_src/partials.py`)

| Cờ | Ý nghĩa |
|---|---|
| `LAUNCH` | `False`: chạy thử, chặn công cụ tìm kiếm, không có CNAME. `True` khi ra mắt trên bgm.com.vn |
| `RECRUIT_LICENSED`, `LICENSE_TEXT` | Bật lĩnh vực Tuyển dụng nhân sự cấp cao khi có Giấy phép hoạt động dịch vụ việc làm |
| `SHOW_NEWS` | Bật mục Tin tức khi có bài đầu tiên |
| `SHOW_BLOG` | Bật mục Góc quản trị (blog) trên menu, chân trang, trang chủ |
| `FORM_ENDPOINT` | URL Web App của Apps Script. Để trống thì form **không gửi được**: bấm gửi chỉ hiện khung hướng dẫn sao chép thông tin và gửi qua Zalo, gọi điện hoặc email. Phải điền trước khi ra mắt |
| `KHAM_DURATION`, `KHAM_FORMAT`, `KHAM_PRICE` | Thời lượng, hình thức, chi phí của gói mở đầu Khám sức khỏe doanh nghiệp. Ô trống thì web không hiện dòng đó |
| `GA_ID` | Mã Google Analytics 4. Để trống thì không gắn |

## Form đăng ký

Form gửi JSON (Content-Type `text/plain`, để không phát sinh yêu cầu kiểm tra CORS) tới Apps Script. Apps Script:
- kiểm tra họ tên, số điện thoại và ô đồng ý;
- loại bỏ gửi trùng (mã `sid`, giữ 6 giờ);
- giới hạn 5 lần mỗi giờ cho mỗi số điện thoại;
- chặn chèn công thức vào bảng tính;
- ghi vào Sheet "BGM Leads" và gửi email báo.

Cách cài đặt có ở đầu file `.gs`. Gửi thành công thì trang chuyển sang `/cam-on/`. Gửi lỗi (mất mạng, quá 20 giây, Apps Script báo lỗi) thì form giữ nguyên thông tin, báo rõ là chưa gửi được và hiện khung gửi qua kênh khác: sao chép thông tin, nhắn Zalo, gọi, email soạn sẵn. Form không bao giờ báo đã gửi khi BGM chưa nhận.

## Bảo mật

- Có CSP qua thẻ meta: chỉ cho chạy script của chính web và một đoạn nội tuyến đã khai báo mã băm. Kết nối ra ngoài chỉ tới Apps Script, cùng Google Analytics nếu bật.
- Không có khóa bí mật trong repo. URL Apps Script là URL công khai, có thể đăng.

## Ra mắt

1. Trỏ DNS của bgm.com.vn về GitHub Pages:
   - bản ghi A tới 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153;
   - bản ghi CNAME `www` tới `phumanhai.github.io`.
2. Đặt `LAUNCH = True`, build, commit, push.
3. Settings → Pages: bật **Enforce HTTPS**.
4. Gửi `sitemap.xml` lên Google Search Console.

## Nguồn ảnh

Mọi ảnh trong `assets/img/` là ảnh minh họa tạo bằng AI, không phải ảnh chụp thật.

- `trang-chu`, `tu-van-quan-tri`, `dao-tao`, `tuyen-dung-cap-cao`, `giai-phap-ai`, `bgm-os`, `chan-dung-ngo-phu-manh`: ảnh minh họa mang hình ảnh anh Ngô Phú Mạnh, do anh tự tạo bằng ChatGPT (gửi ngày 18/12/2026). Người khác trong ảnh là nhân vật do AI tạo, không phải khách hàng hay nhân sự thật.
- `tu-van-quan-tri`: chữ trên sơ đồ tổ chức đã làm mờ vì AI vẽ chữ lỗi. `giai-phap-ai`: màn hình laptop đã làm mờ để số liệu không bị hiểu là dữ liệu thật của khách hàng.
- `doi-ngu`: ảnh minh họa tạo bằng Canva AI từ bản trước.
