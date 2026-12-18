// BGM – nhận đăng ký từ form bgm.com.vn: ghi Google Sheet và gửi email báo đăng ký mới.
// Tạo 17/12/2026, theo cách làm của AIBIZ. Cập nhật 18/12/2026: điền sẵn email nhận báo, thêm hàm chạy thử.
//
// CÀI ĐẶT (CEO làm bằng tài khoản Google của BGM, khoảng 10 phút, không mất phí):
// 1. Mở sheets.new, đặt tên bảng tính "BGM Leads".
// 2. Trong Sheet: Tiện ích mở rộng -> Apps Script. Xóa mã mẫu, dán toàn bộ file này. Bấm Lưu (biểu tượng đĩa).
// 3. Chọn hàm "chayThu" ở thanh trên cùng -> Chạy -> cấp quyền (Xem lại quyền -> chọn tài khoản -> Nâng cao ->
//    Đi tới dự án -> Cho phép). Kết quả đúng: Sheet có thêm 1 dòng "Chạy thử" và hộp thư NOTIFY_EMAIL nhận 1 email.
//    Xóa dòng chạy thử đó trong Sheet sau khi kiểm tra.
// 4. Triển khai -> Tùy chọn triển khai mới -> bánh răng -> Ứng dụng web.
//    Thực thi với tư cách: Tôi. Người có quyền truy cập: Bất kỳ ai. -> Triển khai.
// 5. Sao chép "URL ứng dụng web" (dạng https://script.google.com/macros/s/.../exec). Mở URL đó trên trình duyệt:
//    thấy {"ok":true,"service":"BGM leads"} là được. Gửi URL cho Claude để điền vào FORM_ENDPOINT trong _src/partials.py.
// SỬA MÃ SAU NÀY: Triển khai -> Quản lý các lần triển khai -> sửa (bút chì) -> Phiên bản mới -> Triển khai
//   (giữ nguyên URL đang dùng trên website).
// Giới hạn của Google với tài khoản Gmail thường: khoảng 100 email báo mỗi ngày; Sheet vẫn ghi đủ khi vượt.

var SHEET_NAME = 'BGM Leads';
var NOTIFY_EMAIL = 'phumanhbgm@gmail.com';  // email nhận báo đăng ký mới (để trống = không gửi email)
var SITE_URL = 'https://bgm.com.vn';

var HEADERS = [
  'Thời gian', 'Họ và tên', 'Chức danh', 'Công ty', 'Quy mô', 'Số điện thoại', 'Email', 'Lĩnh vực quan tâm',
  'Nội dung', 'Loại form', 'Vị trí cần tuyển', 'Cấp bậc', 'Địa điểm', 'Thời điểm cần người', 'Tuyển kín',
  'Trang gửi', 'Đồng ý xử lý dữ liệu', 'utm_source', 'utm_medium', 'utm_campaign', 'Referrer', 'Mã lần gửi'
];

function clean_(v, max) {
  v = (v === undefined || v === null) ? '' : String(v).trim();
  if (/^[=+\-@\t\r]/.test(v)) v = "'" + v;   // chặn chèn công thức bảng tính qua form
  return v.slice(0, max || 200);
}

function asText_(v) {                         // giữ số 0 đầu của số điện thoại
  return (v && v.charAt(0) !== "'") ? "'" + v : v;
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

function doGet() {
  return json_({ ok: true, service: 'BGM leads' });
}

function doPost(e) {
  var data = {};
  try { data = JSON.parse((e && e.postData && e.postData.contents) || '{}'); } catch (_) { return json_({ ok: false, error: 'bad_json' }); }
  if (data.website) return json_({ ok: true });                      // ô bẫy chống máy gửi tự động

  var name = clean_(data.name, 80), phone = clean_(data.phone, 20), email = clean_(data.email, 120);
  if (name.length < 2 || phone.replace(/\D/g, '').length < 9) return json_({ ok: false, error: 'missing_required' });
  if (data.consent !== 'co') return json_({ ok: false, error: 'no_consent' });
  if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) email = '';

  // Chống ghi trùng khi người dùng bấm gửi lại: mỗi lần tải trang có một mã (sid), giữ 6 giờ
  var sid = clean_(data.sid, 64), cache = CacheService.getScriptCache();
  if (sid && cache.get('sid_' + sid)) return json_({ ok: true, duplicate: true });
  // Giới hạn tần suất theo số điện thoại: tối đa 5 lần mỗi giờ
  var rk = 'rate_' + phone.replace(/\D/g, ''), n = Number(cache.get(rk) || 0);
  if (n >= 5) return json_({ ok: false, error: 'rate_limited' });

  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(10000);
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sheet = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
    if (sheet.getLastRow() === 0) { sheet.getRange(1, 1, 1, HEADERS.length).setValues([HEADERS]); sheet.setFrozenRows(1); }
    var row = [
      new Date(), name, clean_(data.role, 100), clean_(data.company, 150), clean_(data.size, 40), asText_(phone), email,
      clean_(data.mang_label, 60), clean_(data.message, 1500), clean_(data.kind, 20), clean_(data.position, 120),
      clean_(data.level, 40), clean_(data.place, 120), clean_(data.when, 120), data.confidential === 'co' ? 'Có' : '',
      clean_(data.page, 120), 'Có', clean_(data.utm_source, 100), clean_(data.utm_medium, 100), clean_(data.utm_campaign, 100),
      clean_(data.referrer, 200), sid
    ];
    sheet.appendRow(row);
    if (sid) cache.put('sid_' + sid, '1', 21600);
    cache.put(rk, String(n + 1), 3600);
  } finally {
    lock.releaseLock();
  }

  if (NOTIFY_EMAIL) {
    try {
      var body = [
        'Đăng ký mới từ ' + SITE_URL + clean_(data.page, 120), '',
        'Họ và tên: ' + name, 'Chức danh: ' + clean_(data.role, 100), 'Công ty: ' + clean_(data.company, 150),
        'Quy mô: ' + clean_(data.size, 40), 'Điện thoại/Zalo: ' + phone, 'Email: ' + email,
        'Lĩnh vực quan tâm: ' + clean_(data.mang_label, 60), 'Nội dung: ' + clean_(data.message, 1500), '',
        'Nguồn: ' + [clean_(data.utm_source, 100), clean_(data.utm_medium, 100), clean_(data.utm_campaign, 100)].filter(String).join(' / '),
        'Xem toàn bộ: ' + SpreadsheetApp.getActiveSpreadsheet().getUrl()
      ].join('\n');
      MailApp.sendEmail({ to: NOTIFY_EMAIL, subject: 'BGM – đăng ký mới: ' + name, body: body, replyTo: email || NOTIFY_EMAIL });
    } catch (err) { console.error(err); }
  }
  return json_({ ok: true });
}

// Chạy thử trong trình soạn Apps Script (bước 3 ở đầu file): ghi 1 dòng mẫu và gửi email báo.
function chayThu() {
  var res = doPost({ postData: { contents: JSON.stringify({
    name: 'Chạy thử', phone: '0900000000', consent: 'co', mang_label: 'Khám sức khỏe doanh nghiệp',
    message: 'Dòng chạy thử, xóa sau khi kiểm tra.', kind: 'consult', page: '/', sid: 'thu-' + Date.now()
  }) } });
  console.log(res.getContent());
}
