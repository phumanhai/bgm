/* BGM — bgm.com.vn. Menu, hiệu ứng khi cuộn, bộ lọc chương trình, form đăng ký. Không dùng thư viện ngoài. */
(function(){
  'use strict';
  var cfg = document.getElementById('bgm-js') || {getAttribute:function(){return '';}};
  var ENDPOINT = cfg.getAttribute('data-endpoint') || '';
  var EMAIL = cfg.getAttribute('data-email') || '';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Google Analytics 4: chỉ tải khi trang có data-ga (cấu hình GA_ID trong _src/partials.py)
  var ga = document.documentElement.getAttribute('data-ga');
  if (ga) {
    window.dataLayer = window.dataLayer || [];
    window.gtag = function(){ window.dataLayer.push(arguments); };
    window.gtag('js', new Date()); window.gtag('config', ga, { anonymize_ip: true });
    var s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(ga);
    document.head.appendChild(s);
  }
  function track(name, params){ if (window.gtag) window.gtag('event', name, params || {}); }

  // Ghi nhớ nguồn truy cập (UTM) trong phiên để gửi kèm đăng ký
  var utm = {};
  try { utm = JSON.parse(sessionStorage.getItem('bgm_utm') || '{}'); } catch (_) {}
  var qs = new URLSearchParams(location.search);
  ['utm_source','utm_medium','utm_campaign'].forEach(function(k){ if (qs.get(k)) utm[k] = qs.get(k).slice(0, 100); });
  if (!utm.referrer && document.referrer && document.referrer.indexOf(location.host) === -1) utm.referrer = document.referrer.slice(0, 200);
  try { sessionStorage.setItem('bgm_utm', JSON.stringify(utm)); } catch (_) {}

  // Header đổ bóng khi cuộn + thanh tiến độ đọc
  var h = document.getElementById('site-header');
  if (h) {
    var bar = h.querySelector('.progress'), ticking = false;
    var onScroll = function(){ ticking = false; h.classList.toggle('is-scrolled', window.scrollY > 8);
      var max = document.documentElement.scrollHeight - window.innerHeight;
      if (bar) bar.style.transform = 'scaleX(' + (max > 0 ? Math.min(1, window.scrollY / max) : 0) + ')'; };
    window.addEventListener('scroll', function(){ if (!ticking){ ticking = true; requestAnimationFrame(onScroll); } }, {passive:true}); onScroll();
    // Menu ngang không vừa một dòng (vd. cỡ chữ 200%) → chuyển sang nút "Menu"
    var nav = h.querySelector('.nav'), hc = h.querySelector('.container');
    var fitNav = function(){ h.classList.remove('nav-collapsed');
      if (!nav || getComputedStyle(nav).display === 'none') return;
      var ul = nav.querySelector('ul');
      if (hc.scrollWidth > hc.clientWidth + 1 || ul.scrollWidth > nav.clientWidth + 1 || ul.offsetHeight > 64) h.classList.add('nav-collapsed'); };
    fitNav(); window.addEventListener('resize', fitNav);
    if ('ResizeObserver' in window) new ResizeObserver(fitNav).observe(document.documentElement);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitNav);
  }

  // Bộ lọc chương trình đào tạo
  document.querySelectorAll('[data-filter]').forEach(function(wrap){
    var btns = wrap.querySelectorAll('button'), items = document.querySelectorAll('[data-group]');
    btns.forEach(function(b){ b.addEventListener('click', function(){
      btns.forEach(function(x){ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      var g = b.getAttribute('data-value'), n = 0;
      items.forEach(function(it){ var show = g === 'all' || it.getAttribute('data-group') === g; it.hidden = !show; if (show) n++; });
      var st = document.querySelector('[data-filter-status]'); if (st) st.textContent = n ? 'Đang hiện ' + n + ' ' + (st.getAttribute('data-noun') || 'chương trình') + '.' : (st.getAttribute('data-empty') || 'Chưa có mục nào.');
      var em = document.querySelector('[data-blog-empty]'); if (em) em.hidden = n > 0;
    }); });
  });

  // Menu điện thoại: mở/đóng bằng chạm và bàn phím, Esc để đóng, giữ focus trong menu, trả focus
  var menu = document.getElementById('mobile-menu'), opener = document.querySelector('[data-menu-open]');
  if (menu && opener) {
    var openMenu = function(){ menu.hidden = false; requestAnimationFrame(function(){ menu.classList.add('is-open'); });
      opener.setAttribute('aria-expanded','true'); document.body.style.overflow='hidden';
      setTimeout(function(){ menu.querySelector('[data-menu-close]').focus(); }, 30); };
    var closeMenu = function(){ menu.classList.remove('is-open'); opener.setAttribute('aria-expanded','false');
      document.body.style.overflow=''; setTimeout(function(){ menu.hidden = true; }, reduce ? 0 : 240); opener.focus(); };
    opener.addEventListener('click', openMenu);
    menu.querySelectorAll('[data-menu-close], nav a').forEach(function(el){ el.addEventListener('click', closeMenu); });
    document.addEventListener('keydown', function(e){
      if (menu.hidden) return;
      if (e.key === 'Escape') closeMenu();
      if (e.key === 'Tab'){ var f = menu.querySelectorAll('a,button'); var a = f[0], z = f[f.length-1];
        if (e.shiftKey && document.activeElement === a){ e.preventDefault(); z.focus(); }
        else if (!e.shiftKey && document.activeElement === z){ e.preventDefault(); a.focus(); } }
    });
  }

  // Menu thả xuống (máy tính): rê chuột để xem, bấm mũi tên để mở bằng chạm/bàn phím, Esc hoặc bấm ra ngoài để đóng
  var subBtns = document.querySelectorAll('.nav__toggle');
  var closeSubs = function(except){ subBtns.forEach(function(b){ if (b !== except) b.setAttribute('aria-expanded', 'false'); }); };
  subBtns.forEach(function(b){ b.addEventListener('click', function(e){ e.stopPropagation();
    var open = b.getAttribute('aria-expanded') !== 'true'; closeSubs(b); b.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open) { var f = document.getElementById(b.getAttribute('aria-controls')).querySelector('a'); if (f) f.focus(); } }); });
  document.addEventListener('click', function(e){ if (!e.target.closest || !e.target.closest('.has-sub')) closeSubs(); });
  document.addEventListener('keydown', function(e){ if (e.key !== 'Escape') return;
    var open = document.querySelector('.nav__toggle[aria-expanded="true"]'); if (open){ closeSubs(); open.focus(); } });
  document.querySelectorAll('.has-sub').forEach(function(li){ li.addEventListener('focusout', function(e){
    if (!li.contains(e.relatedTarget)) { var b = li.querySelector('.nav__toggle'); if (b) b.setAttribute('aria-expanded', 'false'); } }); });
  // Menu điện thoại: mở/đóng danh mục con của từng lĩnh vực
  document.querySelectorAll('.mm__toggle').forEach(function(b){ b.addEventListener('click', function(){
    var open = b.getAttribute('aria-expanded') !== 'true', ul = document.getElementById(b.getAttribute('aria-controls'));
    b.setAttribute('aria-expanded', open ? 'true' : 'false'); if (ul) ul.hidden = !open; }); });

  // Trang tài liệu: nút in / lưu PDF
  document.querySelectorAll('[data-print]').forEach(function(b){ b.addEventListener('click', function(){ window.print(); }); });

  // Tài nguyên: nút "Nhận tài liệu" chọn sẵn tài liệu trong form
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('[data-doc]'); if (!a) return;
    var sel = document.querySelector('[data-lead-form] select[name=tai_lieu]'); if (sel) sel.value = a.getAttribute('data-doc');
  });

  // Xuất hiện khi cuộn — mỗi phần tử một lần
  var els = document.querySelectorAll('[data-reveal], .steps, .system-map, .osmap');
  // Ảnh: kích hoạt sớm (trước khi vào khung nhìn ~300px) để không phải chờ khi cuộn tới
  var pics = document.querySelectorAll('[data-unveil]');
  if (reduce || !('IntersectionObserver' in window)) { pics.forEach(function(el){ el.classList.add('is-in'); }); }
  else { var io2 = new IntersectionObserver(function(entries){ entries.forEach(function(en){
      if (en.isIntersecting){ en.target.classList.add('is-in'); io2.unobserve(en.target); } }); }, {rootMargin:'0px 0px 300px 0px', threshold:0});
    pics.forEach(function(el){ io2.observe(el); }); }
  if (reduce || !('IntersectionObserver' in window)) { els.forEach(function(el){ el.classList.add('is-in'); }); }
  else { var io = new IntersectionObserver(function(entries){ entries.forEach(function(en){
      if (en.isIntersecting){ en.target.classList.add('is-in'); io.unobserve(en.target); } }); }, {rootMargin:'0px 0px -8% 0px', threshold:.12});
    els.forEach(function(el){ io.observe(el); }); }

  // Đếm số ở hero (01 → 05 → 10 → 04): chạy một lần khi vào trang
  var counts = document.querySelectorAll('[data-count]');
  if (!reduce && counts.length) {
    counts.forEach(function(el, k){
      var to = +el.getAttribute('data-count'), t0 = null, dur = 1100, delay = 600 + k * 120;
      el.textContent = '00';
      setTimeout(function(){ requestAnimationFrame(function step(ts){
        if (!t0) t0 = ts; var p = Math.min(1, (ts - t0) / dur), e = 1 - Math.pow(1 - p, 3);
        el.textContent = String(Math.round(to * e)).padStart(2, '0');
        if (p < 1) requestAnimationFrame(step); }); }, delay);
    });
  }

  // Thị sai nhẹ cho ảnh nền (chỉ transform, tối đa ~8% chiều cao khung)
  var px = document.querySelectorAll('[data-parallax]');
  if (!reduce && px.length) {
    var ticking = false;
    var paint = function(){ ticking = false; var vh = window.innerHeight;
      px.forEach(function(img){ var box = img.parentElement.getBoundingClientRect();
        if (box.bottom < 0 || box.top > vh) return;
        var p = (vh - box.top) / (vh + box.height); // 0 → 1 khi khung đi qua màn hình
        img.style.transform = 'translate3d(0,' + ((p - .5) * -box.height * .16).toFixed(1) + 'px,0)'; }); };
    window.addEventListener('scroll', function(){ if (!ticking){ ticking = true; requestAnimationFrame(paint); } }, {passive:true});
    paint();
  }

  // Đo bấm gọi, Zalo, email (chỉ khi bật GA4)
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('a[href]'); if (!a) return;
    var href = a.getAttribute('href');
    if (href.indexOf('tel:') === 0) track('click_call');
    else if (href.indexOf('zalo.me') > -1) track('click_zalo');
    else if (href.indexOf('mailto:') === 0) track('click_email');
  });

  // Nút "Đăng ký khám…" ở thẻ gói mở đầu: chọn sẵn lĩnh vực tương ứng trong form
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('[data-pick]'); if (!a) return;
    var r = document.querySelector('[data-lead-form] [name=mang][value="' + a.getAttribute('data-pick') + '"]');
    if (r) r.checked = true;
  });

  // Form đăng ký: kiểm tra khi rời ô và khi gửi; lỗi hiện ngay dưới ô.
  // Có ENDPOINT (Apps Script): gửi thật, thành công mới chuyển sang trang cảm ơn.
  // Không có ENDPOINT hoặc gửi lỗi: KHÔNG báo đã gửi; hiện khung "gửi qua kênh khác" (sao chép, Zalo, gọi, email).
  document.querySelectorAll('[data-lead-form]').forEach(function(form){
    var status = form.querySelector('[data-status]'), btn = form.querySelector('[type=submit]');
    var alt = form.querySelector('[data-alt]'), altMsg = form.querySelector('[data-alt-msg]'), altTitle = form.querySelector('[data-alt-title]');
    var copyBtn = form.querySelector('[data-copy]'), copyStatus = form.querySelector('[data-copy-status]'), mailA = form.querySelector('[data-mailto]');
    var sid = (window.crypto && crypto.randomUUID) ? crypto.randomUUID() : String(Date.now()) + Math.random().toString(16).slice(2);
    var rules = {
      name: function(v){ return v.trim().length > 1; },
      phone: function(v){ return /^(0|\+84)\d{9}$/.test(v.replace(/[\s.\-]/g,'')); },
      email: function(v){ return !v.trim() || /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()); }
    };
    function check(input){
      var ok = input.type === 'checkbox' ? input.checked : (rules[input.name] ? rules[input.name](input.value) : input.value.trim().length > 0);
      var f = input.closest('.field'); if (f) f.classList.toggle('has-error', !ok);
      input.setAttribute('aria-invalid', ok ? 'false' : 'true'); return ok;
    }
    form.querySelectorAll('[required], [name=email]').forEach(function(i){
      i.addEventListener('blur', function(){ if (i.value || i.type === 'checkbox') check(i); }); });

    function collect(){
      var d = {}, fd = new FormData(form);
      fd.forEach(function(v, k){ d[k] = String(v).trim().slice(0, k === 'message' ? 1500 : 200); });
      var mang = form.querySelector('[name=mang]:checked');
      d.mang_label = mang ? mang.parentNode.textContent.trim() : '';
      var doc = form.querySelector('select[name=tai_lieu]');
      if (doc && doc.selectedIndex > 0) d.mang_label = 'Tài liệu: ' + doc.options[doc.selectedIndex].text;
      d.kind = form.getAttribute('data-kind'); d.page = location.pathname; d.sid = sid;
      d.utm_source = utm.utm_source || ''; d.utm_medium = utm.utm_medium || ''; d.utm_campaign = utm.utm_campaign || ''; d.referrer = utm.referrer || '';
      return d;
    }
    function summary(d){
      return ['Đăng ký từ website BGM',
        'Họ và tên: ' + d.name, d.role ? 'Chức danh: ' + d.role : '', d.company ? 'Công ty: ' + d.company : '', d.size ? 'Quy mô: ' + d.size : '',
        'Điện thoại/Zalo: ' + d.phone, d.email ? 'Email: ' + d.email : '', d.mang_label ? (d.kind === 'resource' ? d.mang_label : 'Lĩnh vực quan tâm: ' + d.mang_label) : '',
        d.position ? 'Vị trí cần tuyển: ' + d.position : '', d.level ? 'Cấp bậc: ' + d.level : '', d.place ? 'Địa điểm: ' + d.place : '',
        d.when ? 'Thời điểm cần người: ' + d.when : '', d.confidential === 'co' ? 'Tuyển kín: Có' : '',
        d.message ? 'Nội dung: ' + d.message : ''].filter(Boolean).join('\n');
    }
    // Khung "gửi qua kênh khác": dùng khi chưa nối Apps Script hoặc khi gửi lỗi
    function showAlt(title, msg, d){
      var text = summary(d);
      if (mailA) mailA.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('Đăng ký từ website BGM – ' + d.name) + '&body=' + encodeURIComponent(text);
      if (copyBtn) copyBtn.onclick = function(){
        var ok = function(){ copyStatus.textContent = 'Đã sao chép. Anh/chị mở Zalo hoặc email và dán nội dung để gửi cho BGM.'; };
        var bad = function(){ copyStatus.textContent = 'Máy chưa cho phép sao chép tự động. Anh/chị vui lòng nhắn Zalo hoặc gọi ' + (alt.getAttribute('data-phone') || 'hotline') + '.'; };
        if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(ok, bad);
        else { try { var t = document.createElement('textarea'); t.value = text; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0';
          document.body.appendChild(t); t.select(); var r = document.execCommand('copy'); document.body.removeChild(t); r ? ok() : bad(); } catch (_) { bad(); } }
      };
      altTitle.textContent = title; altMsg.textContent = msg; copyStatus.textContent = '';
      alt.hidden = false; status.textContent = ''; // hộp dự phòng đã có tiêu đề và được focus, không lặp lại dòng trạng thái
      alt.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'nearest' });
      try { alt.focus({ preventScroll: true }); } catch (_) { alt.focus(); }
      track('lead_fallback', { form: form.getAttribute('data-kind'), reason: ENDPOINT ? 'error' : 'no_endpoint' });
    }
    function done(){ var t = form.getAttribute('data-thanks'), doc = form.querySelector('select[name=tai_lieu]');
      if (doc && doc.selectedIndex > 0) t = doc.options[doc.selectedIndex].getAttribute('data-url') || t; track('generate_lead', { form: form.getAttribute('data-kind') });
      status.textContent = 'Đã gửi thành công. BGM sẽ liên hệ lại với anh/chị.'; if (t) location.href = t; }
    function unlock(){ btn.disabled = false; btn.removeAttribute('aria-busy'); }
    var MSG = {
      rate_limited: 'Số điện thoại này đã gửi nhiều lần trong một giờ, nên hệ thống tạm dừng nhận thêm. Các lần gửi trước BGM đã nhận. Nếu cần trao đổi ngay, anh/chị vui lòng nhắn Zalo hoặc gọi.',
      missing_required: 'Hệ thống chưa nhận được họ tên hoặc số điện thoại. Anh/chị vui lòng kiểm tra lại, hoặc gửi qua kênh dưới đây.',
      no_consent: 'Anh/chị cần tích ô đồng ý để BGM được dùng thông tin liên hệ.'
    };

    form.addEventListener('submit', function(e){
      e.preventDefault(); var first = null;
      form.querySelectorAll('[required], [name=email]').forEach(function(i){ if (!check(i) && !first) first = i; });
      if (first){ first.focus(); status.textContent = 'Còn thông tin chưa hợp lệ, vui lòng xem lại các ô được đánh dấu.'; return; }
      var d = collect();
      if (d.website) { done(); return; }  // ô bẫy: máy gửi tự động
      alt.hidden = true;
      if (!ENDPOINT) {
        showAlt('Biểu mẫu trực tuyến chưa nhận được thông tin', d.kind === 'resource'
          ? 'Biểu mẫu trực tuyến chưa hoạt động nên tài liệu chưa mở được và thông tin anh/chị điền CHƯA tới BGM. Anh/chị vui lòng bấm “Sao chép thông tin đã điền” rồi gửi qua Zalo hoặc email, BGM sẽ gửi tài liệu cho anh/chị.'
          : 'Thông tin anh/chị điền CHƯA được gửi tới BGM. Anh/chị vui lòng bấm “Sao chép thông tin đã điền” rồi dán vào Zalo hoặc email, hoặc gọi trực tiếp cho BGM.', d);
        return;
      }
      btn.disabled = true; btn.setAttribute('aria-busy', 'true');  // khóa nút để không gửi trùng
      status.textContent = 'Đang gửi…';
      var ctrl = ('AbortController' in window) ? new AbortController() : null, timer = setTimeout(function(){ if (ctrl) ctrl.abort(); }, 20000);
      // text/plain để không phát sinh yêu cầu kiểm tra CORS; Apps Script trả JSON {ok, error}
      fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(d), redirect: 'follow', signal: ctrl ? ctrl.signal : undefined })
        .then(function(r){ if (!r.ok) throw new Error('http_' + r.status); return r.json(); })
        .then(function(res){ clearTimeout(timer);
          if (res && res.ok) { done(); return; }
          unlock(); var code = (res && res.error) || '';
          if (code === 'no_consent') { status.textContent = MSG.no_consent; var c = form.querySelector('[name=consent]'); if (c) { check(c); c.focus(); } return; }
          showAlt('Chưa gửi được', MSG[code] || 'Hệ thống nhận đăng ký đang gặp lỗi. Thông tin anh/chị điền chưa tới BGM. Anh/chị vui lòng thử lại sau ít phút, hoặc gửi qua kênh dưới đây.', d); })
        .catch(function(err){ clearTimeout(timer); unlock();
          var timeout = err && err.name === 'AbortError';
          showAlt('Chưa gửi được', (timeout ? 'Mạng phản hồi quá lâu' : 'Không kết nối được tới hệ thống nhận đăng ký') +
            ', nên thông tin anh/chị điền chưa tới BGM. Anh/chị vui lòng bấm Gửi lại, hoặc gửi qua kênh dưới đây.', d); });
    });
  });
})();
