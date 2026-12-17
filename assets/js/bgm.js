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
      var st = document.querySelector('[data-filter-status]'); if (st) st.textContent = 'Đang hiện ' + n + ' chương trình.';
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

  // Xuất hiện khi cuộn — mỗi phần tử một lần
  var els = document.querySelectorAll('[data-reveal], [data-unveil], .steps, .system-map, .osmap');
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

  // Form đăng ký: kiểm tra khi rời ô và khi gửi; lỗi hiện ngay dưới ô
  document.querySelectorAll('[data-lead-form]').forEach(function(form){
    var status = form.querySelector('[data-status]'), btn = form.querySelector('[type=submit]');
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
      d.kind = form.getAttribute('data-kind'); d.page = location.pathname; d.sid = sid;
      d.utm_source = utm.utm_source || ''; d.utm_medium = utm.utm_medium || ''; d.utm_campaign = utm.utm_campaign || ''; d.referrer = utm.referrer || '';
      return d;
    }
    function mailtoFallback(d){
      var lines = ['Họ và tên: ' + d.name, 'Chức danh: ' + (d.role || ''), 'Công ty: ' + (d.company || ''), 'Quy mô: ' + (d.size || ''),
        'Điện thoại/Zalo: ' + d.phone, 'Email: ' + (d.email || ''), 'Lĩnh vực quan tâm: ' + (d.mang_label || ''),
        (d.position ? 'Vị trí cần tuyển: ' + d.position : ''), 'Nội dung: ' + (d.message || ''), '', 'Gửi từ trang: ' + location.href];
      var subject = 'Đăng ký tư vấn từ website BGM – ' + d.name;
      location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.filter(function(x){ return x !== null; }).join('\n'));
      status.textContent = 'Máy của anh/chị đã mở thư soạn sẵn gửi tới ' + EMAIL + '. Vui lòng bấm Gửi trong ứng dụng email. Nếu không thấy thư, anh/chị có thể nhắn Zalo hoặc gọi hotline.';
    }
    function done(){ var t = form.getAttribute('data-thanks'); track('generate_lead', { form: form.getAttribute('data-kind') }); if (t) location.href = t; }
    function unlock(){ btn.disabled = false; btn.removeAttribute('aria-busy'); }

    form.addEventListener('submit', function(e){
      e.preventDefault(); var first = null;
      form.querySelectorAll('[required], [name=email]').forEach(function(i){ if (!check(i) && !first) first = i; });
      if (first){ first.focus(); status.textContent = 'Còn thông tin chưa hợp lệ, vui lòng xem lại các ô được đánh dấu.'; return; }
      var d = collect();
      if (d.website) { done(); return; }  // ô bẫy: máy gửi tự động
      btn.disabled = true; btn.setAttribute('aria-busy', 'true');  // khóa nút để không gửi trùng
      if (!ENDPOINT) { mailtoFallback(d); setTimeout(unlock, 3000); return; }
      status.textContent = 'Đang gửi…';
      var ctrl = ('AbortController' in window) ? new AbortController() : null, timer = setTimeout(function(){ if (ctrl) ctrl.abort(); }, 15000);
      // text/plain để không phát sinh yêu cầu kiểm tra CORS; Apps Script trả JSON {ok}
      fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(d), signal: ctrl ? ctrl.signal : undefined })
        .then(function(r){ return r.json(); })
        .then(function(res){ clearTimeout(timer); if (res && res.ok) done(); else throw new Error((res && res.error) || 'loi'); })
        .catch(function(){ clearTimeout(timer); unlock();
          status.innerHTML = 'Chưa gửi được do lỗi kết nối. Anh/chị vui lòng thử lại, hoặc <a href="mailto:' + EMAIL + '">gửi email</a> / nhắn Zalo để BGM liên hệ.'; });
    });
  });
})();
