/* CreaBee demo: language, filters, before/after, gallery, properties and the WhatsApp forms.
   Properties come from data.js, then from the database that /admin edits. */
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var H = document.documentElement, R = H.dataset.r || '', D = window.CB, RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var ar = function () { return H.lang === 'ar'; }, tr = function (e, a) { return ar() ? a : e; }, tx = function (o) { return (o && (ar() ? o.ar || o.en : o.en || o.ar)) || ''; };
  var esc = function (v) { return String(v == null ? '' : v).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var track = function (n, p) { window.va('event', { name: n, data: p || {} }); };
  var num = function () { var w = String(D.info.phone || '').replace(/\D/g, '').replace(/^00/, ''); return /^961/.test(w) ? w : '961' + w.replace(/^0/, ''); };
  var wa = function (t) { return 'https://wa.me/' + num() + '?text=' + encodeURIComponent(t); };
  var url = function (i) { return /^(https?:|data:)/.test(i) ? i : R + i; };
  var TY = { apartment: ['Apartment', 'شقة'], villa: ['House or villa', 'بيت أو فيلا'], land: ['Land', 'أرض'], commercial: ['Commercial', 'تجاري'] }, ty = function (k) { return TY[k] ? tr(TY[k][0], TY[k][1]) : ''; };

  var flt = '';
  function props() {
    var L = (D.props || []).filter(function (p) { return !p.hidden; });
    var F = $('#pf');
    if (F) { var ks = [['', tr('All', 'الكل')], ['sale', tr('For sale', 'للبيع')], ['rent', tr('For rent', 'للإيجار')]].concat(Object.keys(TY).map(function (k) { return [k, ty(k)]; })).filter(function (x) { return !x[0] || L.some(function (p) { return p.deal === x[0] || p.type === x[0]; }); }); F.innerHTML = ks.map(function (x) { return '<button type="button" data-f="' + x[0] + '" class="' + (flt === x[0] ? 'on' : '') + '">' + x[1] + '</button>'; }).join(''); }
    $$('[data-props]').forEach(function (el) {
      var M = L.filter(function (p) { return !F || !flt || p.deal === flt || p.type === flt; }).slice(0, +el.dataset.props);
      el.innerHTML = M.length ? M.map(function (p) {
        var nm = tx(p.name), im = (p.imgs || [])[0], ask = tr('Hi CreaBee! I’m interested in: ' + nm, 'مرحبًا CreaBee! يهمّني هذا العقار: ' + nm) + (tx(p.place) ? ' (' + tx(p.place) + ')' : '');
        var fx = [p.deal === 'rent' ? tr('For rent', 'للإيجار') : tr('For sale', 'للبيع'), p.area ? '\u2066' + (+p.area).toLocaleString('en-US') + '\u2069 ' + tr('m²', 'م²') : '', p.beds ? p.beds + ' ' + tr('bedrooms', 'غرف نوم') : '', tx(p.place)].filter(Boolean);
        return '<article class="prp' + (p.sold ? ' sld' : '') + '"><button type="button" class="ph" ' + (im ? 'data-set="' + esc((p.imgs || []).map(url).join('|')) + '"' : 'disabled') + '>' + (im ? '<img src="' + esc(url(im)) + '" alt="' + esc(nm) + '" loading="lazy" decoding="async">' : '') + '</button><div class="prb"><h3>' + esc(nm) + '</h3><div class="fx">' + fx.map(function (x) { return '<span>' + esc(x) + '</span>'; }).join('') + '</div>' + (tx(p.desc) ? '<p>' + esc(tx(p.desc)) + '</p>' : '') + '<div class="prf"><b>' + (p.sold ? (p.deal === 'rent' ? tr('Rented', 'تم تأجيره') : tr('Sold', 'تم بيعه')) : p.price ? '\u2066$' + (+p.price).toLocaleString('en-US') + '\u2069' + (p.deal === 'rent' ? tr(' a month', ' شهريًا') : '') : tr('Price on request', 'السعر عند الطلب')) + '</b>' + (p.sold ? '' : '<a class="btn" data-lead target="_blank" rel="noopener" href="' + wa(ask) + '"><span>' + tr('Ask on WhatsApp', 'اسأل على واتساب') + '</span></a>') + '</div></div></article>';
      }).join('') : '<p class="none">' + tr('Nothing here right now. Tell us what you want below and we’ll look for it.', 'لا شيء هنا حاليًا. أخبرنا بما تريد في الأسفل ونبحث لك عنه.') + '</p>';
    });
  }
  function open() { var p = {}; new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Beirut', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).forEach(function (x) { p[x.type] = x.value; }); var h = +p.hour, y = p.weekday === 'Sun' ? 0 : p.weekday === 'Sat' ? h >= 8 && h < 13 : h >= 8 && h < 17; $$('[data-open]').forEach(function (e) { e.classList.toggle('yes', !!y); e.textContent = y ? tr('Office open now', 'المكتب مفتوح الآن') : tr('Office closed now', 'المكتب مغلق الآن'); }); }
  function links() {
    $$('[data-wa]').forEach(function (a) { var k = a.dataset.wa, t = tr('Hi CreaBee! I have a question.', 'مرحبًا CreaBee! لديّ سؤال.'); if (k === 'abroad') t = tr('Hi CreaBee! I live abroad and I want to build in Lebanon.', 'مرحبًا CreaBee! أعيش في الخارج وأريد أن أبني في لبنان.'); else if (k) { k = k.split('|'); t = tr('Hi CreaBee! I saw this project and want something like it: ' + k[0], 'مرحبًا CreaBee! رأيت هذا المشروع وأريد شيئًا مشابهًا: ' + k[1]); } a.href = wa(t); });
    $$('[data-call]').forEach(function (a) { a.href = 'tel:+' + num(); }); $$('[data-mail]').forEach(function (a) { a.href = 'mailto:' + D.info.email; a.textContent = D.info.email; });
  }
  function paint() {
    $$('[data-en]').forEach(function (e) { e.textContent = e.dataset[ar() ? 'ar' : 'en']; }); $$('[data-ph-en]').forEach(function (e) { e.placeholder = e.dataset[ar() ? 'phAr' : 'phEn']; });
    var l = $('#lang'); l.textContent = ar() ? 'English' : 'عربي'; l.setAttribute('aria-label', ar() ? 'English' : 'العربية'); $$('.err').forEach(function (e) { e.textContent = ''; }); props(); links(); open();
  }
  paint();
  $('#lang').onclick = function () { var f = function () { var a = !ar(); H.lang = a ? 'ar' : 'en'; H.dir = a ? 'rtl' : 'ltr'; try { localStorage.setItem('cb-lang', H.lang); } catch (e) {} paint(); }; if (document.startViewTransition && !RM) document.startViewTransition(f); else f(); };

  var IO = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); IO.unobserve(e.target); } }); }, { rootMargin: '0px 0px -7% 0px' });
  $$('.rv').forEach(function (e) { var s = [].filter.call(e.parentNode.children, function (x) { return x.classList.contains('rv'); }); e.style.setProperty('--i', Math.min(s.indexOf(e), 4)); IO.observe(e); });

  /* before / after shows itself once, then follows the taps */
  $$('.ba').forEach(function (b) {
    var go = function (v) { b.dataset.ba = v; $$('[data-s]', b).forEach(function (x) { x.classList.toggle('on', x.dataset.s === String(v)); x.setAttribute('aria-pressed', x.dataset.s === String(v)); }); }, touched = 0;
    b.addEventListener('click', function (e) { var s = e.target.closest('[data-s]'); if (s) { touched = 1; go(s.dataset.s); track('before_after'); } });
    if (!RM) { go(0); new IntersectionObserver(function (es, o) { if (es[0].isIntersecting) { o.disconnect(); setTimeout(function () { if (!touched) go(1); }, 1500); } }, { threshold: .6 }).observe(b); }
  });

  /* project filters */
  if ($('#fl')) $('#fl').onclick = function (e) { var b = e.target.closest('button'); if (!b) return; $$('button', this).forEach(function (x) { x.classList.toggle('on', x === b); }); var k = b.dataset.k; $('#gr').classList.toggle('f', !!k); $$('#gr [data-k], #ls [data-k]').forEach(function (x) { var y = !k || x.dataset.k === k; x.hidden = !y; if (y) { x.classList.add('on'); x.classList.remove('fd'); x.offsetWidth; x.classList.add('fd'); } }); track('filter_projects', { k: k || 'all' }); };
  document.addEventListener('click', function (e) {
    var f = e.target.closest('[data-f]'); if (f) { flt = f.dataset.f; props(); $$('.prp').forEach(function (x) { x.classList.add('fd'); }); }
    if (e.target.closest('[data-wa]')) track('whatsapp_click'); if (e.target.closest('[data-lead]')) track('property_lead'); if (e.target.closest('[data-call]')) track('call_click'); if (e.target.closest('[data-map]')) track('map_click');
    var g = e.target.closest('[data-full]'), s = e.target.closest('[data-set]'); if (g) { var A = $$('[data-full]'); show(A.map(function (x) { return x.dataset.full; }), A.indexOf(g), g); } if (s) show(s.dataset.set.split('|'), 0, s);
  });
  var LB = $('#lb'), set = [], at = 0, back;
  function draw() { var i = $('img', LB), n = i.cloneNode(); n.src = set[at]; i.replaceWith(n); $('[data-p]').hidden = $('[data-n]').hidden = set.length < 2; }
  function show(a, i, el) { set = a; at = i; back = el; LB.hidden = false; document.body.style.overflow = 'hidden'; draw(); $('[data-x]').focus(); }
  function shut() { LB.hidden = true; document.body.style.overflow = ''; if (back) back.focus({ preventScroll: true }); }
  var step = function (d) { at = (at + d + set.length) % set.length; draw(); };
  LB.onclick = function (e) { if (e.target.closest('[data-p]')) step(-1); else if (e.target.closest('[data-n]')) step(1); else if (!e.target.closest('img') || e.target.closest('[data-x]')) shut(); };
  addEventListener('keydown', function (e) { if (LB.hidden) return; if (e.key === 'Escape') shut(); if (e.key === 'ArrowRight') step(1); if (e.key === 'ArrowLeft') step(-1); });
  var x0; LB.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true }); LB.addEventListener('touchend', function (e) { var d = e.changedTouches[0].clientX - x0; if (Math.abs(d) > 45 && set.length > 1) step(d < 0 ? 1 : -1); });

  /* forms open WhatsApp with everything written */
  var q = new URLSearchParams(location.search).get('for'), pre = q && $('[data-form=start] input[value="' + q.replace(/[^a-z]/g, '') + '"]'); if (pre) pre.checked = true;
  $$('[data-form]').forEach(function (F) {
    F.oninput = function () { $('.err', F).textContent = ''; };
    F.onsubmit = function (e) {
      e.preventDefault(); var k = F.dataset.form, v = function (n) { return F.elements[n] ? String(F.elements[n].value || '').trim() : ''; }, er = function (t, el) { $('.err', F).textContent = t; el.focus(); };
      if (k === 'start' && !v('for')) return er(tr('Pick what you need first.', 'اختر ما تحتاجه أولًا.'), $('[name=for]', F));
      var miss = $$('[required]', F).filter(function (x) { return !x.value.trim(); })[0]; if (miss) return er(tr('Fill in: ', 'املأ: ') + $('span', miss.closest('label')).textContent, miss);
      var c = k === 'start' && $('[name=for]:checked + span', F), L = [k === 'start' ? tr('Hi CreaBee! I want to start a project.', 'مرحبًا CreaBee! أريد أن أبدأ مشروعًا.') : k === 'want' ? tr('Hi CreaBee! I’m looking for a property.', 'مرحبًا CreaBee! أبحث عن عقار.') : tr('Hi CreaBee! I have a property to sell or rent out.', 'مرحبًا CreaBee! لديّ عقار للبيع أو الإيجار.'), ''];
      if (c) L.push(tr('I need: ', 'أحتاج: ') + c.textContent);
      [['what', tr('Property: ', 'العقار: ')], ['area', tr('Location: ', 'الموقع: ')], ['size', tr('Size: ', 'المساحة: '), tr(' m²', ' م²')], ['budget', tr('Budget: $', 'الميزانية: $')], ['note', tr('Details: ', 'التفاصيل: ')], ['name', tr('Name: ', 'الاسم: ')]].forEach(function (x) { if (v(x[0])) L.push(x[1] + v(x[0]) + (x[2] || '')); });
      var U = wa(L.join('\n')), b = $('.btn', F), s = $('span', b); track('lead_' + k, c ? { need: v('for') } : {}); b.classList.add('ok'); s.textContent = tr('Opening WhatsApp...', 'جارٍ فتح واتساب...'); window.open(U, '_blank') || (location.href = U); setTimeout(function () { b.classList.remove('ok'); s.textContent = s.dataset[ar() ? 'ar' : 'en']; }, 2400);
    };
  });

  /* live properties */
  var DB = { url: 'https://uzlgaitfdvprzfphberr.supabase.co', key: 'sb_publishable_BR8Z7UgQWWT9h4SrDeAiIw_vnrzltJC' };
  var live = function (d) { if (!d || !d.menu) return; D.props = d.menu; if (d.info) D.info = Object.assign({}, D.info, d.info); props(); links(); };
  try { live(JSON.parse(localStorage.getItem('cb-live'))); } catch (e) {}
  fetch(DB.url + '/rest/v1/rpc/client_public', { method: 'POST', cache: 'no-store', headers: { apikey: DB.key, 'Content-Type': 'application/json' }, body: JSON.stringify({ p_site: 'creabee' }) }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) { if (d && d.menu) { try { localStorage.setItem('cb-live', JSON.stringify(d)); } catch (e) {} live(d); } }).catch(function () {});
})();
