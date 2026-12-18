# Hướng dẫn thêm bài cho Góc quản trị

Mỗi bài viết là **một file `.md`** trong thư mục `_src/goc-quan-tri/`. Web tự sinh trang bài, cập nhật trang danh sách, khối "Bài viết mới" trên trang chủ, sitemap, RSS và llms.txt.

## Định hướng nội dung

Góc quản trị là **kiến thức quản trị chung cho mọi doanh nghiệp**, không riêng doanh nghiệp vừa và nhỏ (SME).

- Viết cho người đọc là lãnh đạo, Ban điều hành, quản lý và người làm nhân sự ở doanh nghiệp nói chung. Dùng "doanh nghiệp", "tổ chức", "lãnh đạo", "Ban điều hành"; không dùng "SME", "doanh nghiệp vừa và nhỏ", "chủ doanh nghiệp nhỏ" trong tiêu đề, mô tả, tóm tắt và đường dẫn.
- Khi cách làm khác nhau theo quy mô, nêu cả hai phía: doanh nghiệp đang tăng trưởng (ít cấp, ít đơn vị) và tập đoàn hay doanh nghiệp nhiều đơn vị (công ty mẹ, công ty thành viên, khối dùng chung).
- Câu hỏi thường gặp không đặt theo quy mô kiểu "doanh nghiệp nhỏ có nên…"; nếu cần, hỏi "quy mô doanh nghiệp ảnh hưởng thế nào đến…".
- Định vị SME ở các trang dịch vụ (Tư vấn quản trị, Đào tạo, Giải pháp AI…) giữ nguyên; quy định này chỉ áp dụng cho bài viết Góc quản trị.

## Các bước

1. Sao chép một bài có sẵn, ví dụ `luong-3p-bat-dau-tu-dau.md`, đổi tên theo nội dung, viết không dấu, nối bằng gạch ngang. Tên file là đường dẫn của bài, ví dụ `ke-hoach-kinh-doanh-nam.md` thành `bgm.com.vn/goc-quan-tri/ke-hoach-kinh-doanh-nam/`.
2. Sửa phần khai báo ở đầu file (giữa hai dòng `---`) và viết nội dung.
3. Chạy `python _src/build.py` ở thư mục repo, xem thử bằng `python -m http.server 8080`.
4. Commit và push lên `main`. GitHub Pages cập nhật sau khoảng 1 phút.

Xóa một bài: xóa file `.md` rồi build lại. Web tự gỡ trang của bài đã xóa.

## Phần khai báo đầu bài

```
---
tieu_de: Tiêu đề bài, nên dưới 65 ký tự
mo_ta: Một đến hai câu tóm tắt, khoảng 120–160 ký tự. Dùng cho Google, thẻ bài và chia sẻ Facebook/Zalo.
chuyen_muc: Lương 3P & KPI
ngay_dang: 2026-12-18
ngay_cap_nhat: 2026-12-18
anh: bai-viet-ke-hoach-nam
anh_mo_ta: Mô tả ảnh cho người dùng trình đọc màn hình
tom_tat:
  - Ý chính 1
  - Ý chính 2
  - Ý chính 3
---
```

| Mục | Bắt buộc | Ghi chú |
|---|---|---|
| `tieu_de` | Có | Tiêu đề hiện trên trang và trên Google |
| `mo_ta` | Có | Mô tả ngắn |
| `chuyen_muc` | Có | Một trong: Quản trị nhân sự · Lương 3P & KPI · Đào tạo lãnh đạo · AI cho doanh nghiệp · Tái cấu trúc tổ chức. Thêm chuyên mục ở `BLOG_CATS` trong `_src/goc_quan_tri.py` |
| `ngay_dang` | Có | Dạng `năm-tháng-ngày` |
| `ngay_cap_nhat` | Không | Sửa ngày này mỗi khi cập nhật nội dung đáng kể |
| `anh` | Không | Ảnh bìa riêng, tỷ lệ 16:9. Ghi tên bộ ảnh trong `assets/img/`, vd. `bai-viet-ke-hoach-nam` (dùng file `-800.webp` và `-1600.webp`). **Bỏ trống thì bài tự dùng ảnh mặc định của chuyên mục** (xem mục "Ảnh bìa" bên dưới) |
| `anh_mo_ta` | Không | Mô tả ảnh, chỉ cần khi có `anh` riêng. Ảnh tạo bằng AI thì ghi "(ảnh minh họa)" |
| `tom_tat` | Không | 3–5 ý, hiện thành khung "Tóm tắt nhanh" đầu bài |
| `duong_dan` | Không | Đặt đường dẫn khác tên file |
| `duong_dan_cu` | Không | Khi đổi tên file (đổi đường dẫn) của bài đã đăng, ghi đường dẫn cũ ở đây, vd. `luong-3p-cho-doanh-nghiep-vua-va-nho`. Web tự tạo trang chuyển hướng để link cũ không gãy. Nhiều đường dẫn cũ thì cách nhau bằng dấu phẩy |
| `bai_mau` | Không | `co` = bài mẫu: hiện nhãn "Bài mẫu", không vào sitemap, RSS và không cho Google lập chỉ mục. Bài thật bỏ dòng này |

## Ảnh bìa

### Ảnh mặc định theo chuyên mục

Bài không ghi `anh:` thì tự dùng ảnh của chuyên mục. Ảnh này hiện ở đầu bài, thẻ bài trong trang danh sách, khối "Bài viết mới" trên trang chủ và khi chia sẻ lên Facebook/Zalo.

| Chuyên mục | Bộ ảnh | Cảnh |
|---|---|---|
| Quản trị nhân sự | `bai-viet-quan-tri-nhan-su` | Cán bộ nhân sự trao đổi với hai nhân viên |
| Lương 3P & KPI | `bai-viet-luong-3p-kpi` | Hai lãnh đạo xem bảng biểu đồ |
| Đào tạo lãnh đạo | `bai-viet-dao-tao-lanh-dao` | Chuyên gia đứng lớp |
| AI cho doanh nghiệp | `bai-viet-ai-cho-doanh-nghiep` | Nhóm bốn người quanh máy tính xách tay |
| Tái cấu trúc tổ chức | `bai-viet-tai-cau-truc-to-chuc` | Ban lãnh đạo sắp xếp thẻ ghi chú trên bảng trắng |

Đổi ảnh một chuyên mục: chạy lệnh ở bước 3 bên dưới với đúng tên bộ ảnh của chuyên mục đó, file cũ sẽ được ghi đè. Mô tả ảnh mặc định nằm ở `CAT_IMG` trong `_src/goc_quan_tri.py`.

### Ảnh riêng cho một bài

Tạo ảnh bằng ChatGPT hoặc Canva AI, không tự vẽ.

1. Mở công cụ tạo ảnh, chọn tỷ lệ **16:9**, dán prompt mẫu dưới đây và sửa phần trong ngoặc vuông theo nội dung bài.
2. Chọn ảnh ưng ý nhất, tải về dạng JPG hoặc PNG, độ phân giải lớn nhất.
3. Chạy lệnh (thay tên file và tên ảnh):

```
python3 _src/anh_bai_viet.py ~/Downloads/anh-tai-ve.png bai-viet-ke-hoach-nam
```

Lệnh tự cắt đúng 16:9 và xuất hai file webp nhẹ (800 và 1600 px) vào `assets/img/`.

4. Trong đầu bài ghi `anh: bai-viet-ke-hoach-nam` và `anh_mo_ta: ... (ảnh minh họa)`.

**Prompt mẫu** (viết tiếng Anh cho ảnh đẹp hơn):

```
Realistic editorial business photograph, 16:9. [Bối cảnh: a modern office meeting room in Hanoi, Vietnam]. [Nhân vật và hành động: a Vietnamese management consultant in his 40s, navy suit, discussing (chủ đề bài, vd. an annual business plan / a KPI dashboard / an organization chart) with two Vietnamese business owners]. Documents and screens show abstract shapes only. Natural daylight, color palette dominated by deep navy blue and clean white, with a small warm orange accent. Calm, trustworthy, professional mood, shallow depth of field, 35mm lens, authentic and candid. Absolutely no text, letters, numbers, logos or watermarks anywhere in the image.
```

Lưu ý: không có chữ trong ảnh (chữ do AI tạo thường sai chính tả); người trong ảnh là người Việt, bối cảnh văn phòng Việt Nam; tránh ảnh giống người thật có tên tuổi.

## Cách viết nội dung

- `## Tiêu đề mục`: mục lớn, tự đưa vào mục lục bài.
- `### Tiêu đề mục con`
- Đoạn văn cách nhau một dòng trống.
- Danh sách: dòng bắt đầu bằng `- ` hoặc `1. `
- `**chữ đậm**`, `*chữ nghiêng*`, liên kết `[chữ](/tu-van-quan-tri/)`. Liên kết trong web viết bắt đầu bằng `/`.
- Câu trích nổi bật: dòng bắt đầu bằng `> `
- Không dùng ký tự `~` trong bài (web dùng ký tự này để giữ chữ không bị ngắt dòng).

### Câu hỏi thường gặp (cuối bài)

Viết đúng tiêu đề `## Câu hỏi thường gặp`, rồi mỗi câu hỏi là một `###`, câu trả lời ngay dưới. Web tự dựng khối hỏi đáp và dữ liệu FAQ cho Google, ChatGPT, Gemini.

```
## Câu hỏi thường gặp

### Câu hỏi 1?

Câu trả lời ngắn, đi thẳng vào ý, 2–4 câu.
```

## Viết để lên Google và được AI trích dẫn (SEO, GEO)

- Trả lời câu hỏi chính ngay ở đoạn đầu và trong "Tóm tắt nhanh". AI thường trích các câu ngắn, rõ, đứng độc lập.
- Mỗi mục `##` nên là một câu hỏi người đọc hay tìm, ví dụ "Lương 3P là gì?", "Khi nào nên tái cấu trúc?".
- Có 3–5 câu hỏi thường gặp, mỗi câu trả lời tự đủ nghĩa.
- Dẫn liên kết tới trang dịch vụ liên quan (Tư vấn quản trị, Đào tạo, Giải pháp AI) và tới bài khác cùng chuyên mục.
- Không bịa số liệu, khách hàng hay dự án. Số liệu thì ghi nguồn. Kinh nghiệm cá nhân thì viết rõ là kinh nghiệm của tác giả.
- Cập nhật `ngay_cap_nhat` khi sửa bài; Google và AI ưu tiên nội dung còn mới.

## Lưu ý

- Web đang chạy thử nên mọi trang đều chặn Google. Khi ra mắt, đặt `LAUNCH = True` trong `_src/partials.py` (xem README).
- Tắt cả mục Góc quản trị: đặt `SHOW_BLOG = False` trong `_src/partials.py`.
