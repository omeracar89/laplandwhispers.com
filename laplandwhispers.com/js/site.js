/* Lapland Whispers – behaviour for the static pages. No dependencies. */
(function () {
  'use strict';
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Texts the script writes, in the language of the page.
  var MSG = {
    en: ['Back to the page', 'Please add your name.', 'Please check your email address, so we can reply.', 'Tell us a little about what you have in mind.', 'Sending…', 'Thank you. Your request has reached us and we will reply personally, usually within a day.', 'That did not go through. Please try again, or write to service@laplandwhispers.com.'],
    fi: ['Takaisin sivulle', 'Lisää nimesi.', 'Tarkista sähköpostiosoite, jotta voimme vastata.', 'Kerro hieman, mitä sinulla on mielessä.', 'Lähetetään…', 'Kiitos. Kyselysi on perillä, ja vastaamme henkilökohtaisesti, yleensä vuorokauden kuluessa.', 'Lähetys ei onnistunut. Yritä uudelleen tai kirjoita osoitteeseen service@laplandwhispers.com.'],
    ja: ['ページに戻る', 'お名前をご入力ください。', 'お返事できるよう、メールアドレスをご確認ください。', 'お考えの内容を少しお聞かせください。', '送信中…', 'ありがとうございます。お問い合わせを受け取りました。通常1日以内に、私たちが直接お返事します。', '送信できませんでした。もう一度お試しいただくか、service@laplandwhispers.com までメールをお送りください。'],
    zh: ['返回页面', '请填写您的姓名。', '请检查您的电子邮箱，以便我们回复。', '请简单介绍一下您的想法。', '正在发送…', '谢谢。我们已收到您的咨询，通常会在一天内亲自回复。', '发送未成功。请重试，或写信至 service@laplandwhispers.com。'],
    ko: ['페이지로 돌아가기', '이름을 입력해 주세요.', '답변을 드릴 수 있도록 이메일 주소를 확인해 주세요.', '어떤 계획이신지 간단히 알려주세요.', '보내는 중…', '감사합니다. 문의가 잘 도착했습니다. 보통 하루 안에 저희가 직접 답해 드립니다.', '전송되지 않았습니다. 다시 시도하시거나 service@laplandwhispers.com으로 메일을 보내주세요.'],
    ar: ['العودة إلى الصفحة', 'يرجى إضافة اسمكم.', 'يرجى التحقق من البريد الإلكتروني كي نتمكن من الرد.', 'أخبرونا قليلًا بما تفكرون فيه.', 'جارٍ الإرسال…', 'شكرًا لكم. وصلنا طلبكم وسنردّ عليكم شخصيًا، عادةً خلال يوم واحد.', 'لم يتم الإرسال. حاولوا مرة أخرى أو راسلونا على service@laplandwhispers.com.']
  };
  var lang = (document.documentElement.lang || 'en').slice(0, 2);
  var TEXT = MSG[lang] || MSG.en;

  // Language menu: close on Escape or a click elsewhere.
  var menu = document.querySelector('details.hd-lang');
  if (menu) {
    document.addEventListener('click', function (e) { if (menu.open && !menu.contains(e.target)) menu.open = false; });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); }
    });
  }

  // Floating request button: appears once the first frame has scrolled away.
  var dock = document.querySelector('.dock');
  var first = document.querySelector('.reel > .fr');
  if (dock && first) {
    var queued = false;
    var place = function () {
      queued = false;
      var on = window.scrollY > first.offsetHeight - 96;
      dock.style.visibility = on ? 'visible' : 'hidden';
      dock.style.opacity = on ? '1' : '0';
    };
    window.addEventListener('scroll', function () { if (!queued) { queued = true; requestAnimationFrame(place); } }, { passive: true });
    place();
  }

  // The floating buttons step aside for the live player and for the request form.
  if (dock && window.IntersectionObserver) {
    var inView = [];
    var watch = new IntersectionObserver(function (list) {
      list.forEach(function (e) {
        inView = inView.filter(function (t) { return t !== e.target; });
        if (e.isIntersecting) inView.push(e.target);
      });
      dock.style.display = inView.length ? 'none' : '';
    }, { threshold: 0.3 });
    Array.prototype.forEach.call(document.querySelectorAll('.live, form[data-enquiry]'), function (el) { watch.observe(el); });
  }

  // Film: a silent loop behind the page; the whole film with sound on request.
  var film = document.querySelector('video[data-film]');
  if (film) {
    var stage = film.parentElement;
    var loopSrc = film.getAttribute('src');
    var fullSrc = film.getAttribute('data-full');
    var play = stage.querySelector('button.btn');
    var mute = document.createElement('button');
    mute.type = 'button'; mute.className = 'btn mute';
    mute.textContent = TEXT[0];
    if (play) mute.style.cssText = play.style.cssText + ';width:auto;padding:0 18px;background:rgba(6,10,16,0.6)';
    mute.style.display = 'none';
    stage.appendChild(mute);
    if (still) { film.removeAttribute('autoplay'); film.pause(); }
    var quiet = function () {
      stage.classList.remove('sounding'); mute.style.display = 'none';
      film.controls = false; film.muted = true; film.loop = true; film.src = loopSrc;
      if (!still) { var p = film.play(); if (p && p.catch) p.catch(function () {}); }
      if (play) play.focus({ preventScroll: true });
    };
    var sound = function () {
      stage.classList.add('sounding'); mute.style.display = 'inline-flex';
      film.loop = false; film.muted = false; film.controls = true; film.src = fullSrc;
      var p = film.play(); if (p && p.catch) p.catch(function () {});
      stage.scrollIntoView({ block: 'start' });
    };
    if (play) play.addEventListener('click', sound);
    mute.addEventListener('click', quiet);
    film.addEventListener('ended', function () { if (stage.classList.contains('sounding')) quiet(); });
  }

  // Live camera: ask our own server whether it is on air. YouTube loads only when the visitor opens the live view.
  // Every link to #live starts the picture at once, also from the other pages. Until the answer is in, or if
  // the picture may not play here, the button is a plain link to /live, which opens the broadcast on YouTube.
  var live = document.querySelector('.live'), start = null, asked = 0;
  try { if (live && location.hash === '#live' && sessionStorage.getItem('live') === '1') asked = Date.now(); sessionStorage.removeItem('live'); } catch (e) {}
  Array.prototype.forEach.call(document.querySelectorAll('a[href$="#live"]'), function (a) {
    a.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return;
      if (!live) { try { sessionStorage.setItem('live', '1'); } catch (x) {} return; }
      if (start) { e.preventDefault(); start(); } else asked = Date.now();
    });
  });
  if (document.querySelector('[data-live]') && window.fetch) {
    fetch('/api/live').then(function (r) { return r.ok ? r.json() : {}; }).then(function (s) {
      if (!s.live) return;
      Array.prototype.forEach.call(document.querySelectorAll('[data-live]'), function (el) { el.hidden = false; });
      if (!live) return;
      var clock = live.querySelector('.live-clock'), place = clock.textContent;
      var tick = function () {
        try { clock.textContent = place + ' ' + new Intl.DateTimeFormat(lang === 'ar' ? 'ar-u-nu-latn' : lang, { hour: '2-digit', minute: '2-digit', hour12: false, timeZone: 'Europe/Helsinki' }).format(new Date()); } catch (e) {}
      };
      tick(); setInterval(tick, 15000);
      if (!s.embed || !/^[\w-]{11}$/.test(s.id)) return;
      var go = live.querySelector('.live-go');
      go.querySelector('[data-out]').hidden = true; go.querySelector('[data-here]').hidden = false;
      go.setAttribute('role', 'button');
      start = function () {
        if (!live.classList.contains('on')) {
          var f = document.createElement('iframe');
          f.title = live.getAttribute('aria-label');
          f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true;
          f.referrerPolicy = 'strict-origin-when-cross-origin';
          f.src = 'https://www.youtube-nocookie.com/embed/' + s.id + '?autoplay=1&mute=1&playsinline=1&rel=0&enablejsapi=1&origin=' + encodeURIComponent(location.origin);
          // YouTube sometimes starts a long broadcast hours back: ask for its newest moment.
          f.addEventListener('load', function () {
            var now = function () { f.contentWindow.postMessage(JSON.stringify({ event: 'command', func: 'seekTo', args: [1e9, true] }), 'https://www.youtube-nocookie.com'); };
            setTimeout(now, 1500); setTimeout(now, 5000);
          });
          live.classList.add('on'); live.textContent = ''; live.appendChild(f); f.focus({ preventScroll: true });
        }
        live.scrollIntoView({ block: 'start' });
      };
      go.addEventListener('click', function (e) {
        if (e.metaKey || e.ctrlKey || e.shiftKey) return;
        e.preventDefault(); start();
      });
      if (Date.now() - asked < 8000) start();   // a late answer must not move a visitor who has read on
    }).catch(function () {});
  }

  // Keyboard focus inside the layered frames: bring the frame fully into view.
  document.addEventListener('focusin', function (e) {
    var t = e.target; if (!t || !t.closest || !t.matches || !t.matches(':focus-visible')) return;
    var fr = t.closest('.fr'); if (!fr || getComputedStyle(fr).position !== 'sticky') return;
    var reel = fr.parentElement, rw = reel.clientWidth || 1, rows = 0;
    var base = reel.getBoundingClientRect().top + window.scrollY, el = fr.previousElementSibling;
    while (el) {
      if (el.classList.contains('fr')) { rows += el.offsetWidth / rw; el = el.previousElementSibling; }
      else { base = el.getBoundingClientRect().bottom + window.scrollY; break; }
    }
    var top = base + Math.floor(rows + 0.01) * fr.offsetHeight;
    if (Math.abs(window.scrollY - top) > 4) window.scrollTo(0, top);
  });

  // Request forms.
  var forms = document.querySelectorAll('form[data-enquiry]');
  Array.prototype.forEach.call(forms, function (form) {
    var status = form.querySelector('.status');
    var say = function (text) { status.textContent = text; };
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = form.elements.name, email = form.elements.email, msg = form.elements.message;
      if (!name.value.trim()) { say(TEXT[1]); name.focus(); return; }
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email.value.trim())) { say(TEXT[2]); email.focus(); return; }
      if (msg && msg.required && !msg.value.trim()) { say(TEXT[3]); msg.focus(); return; }
      var data = { kind: form.getAttribute('data-enquiry'), page: location.pathname, lang: lang };
      Array.prototype.forEach.call(form.elements, function (el) { if (el.name) data[el.name] = el.value; });
      form.setAttribute('aria-busy', 'true'); say(TEXT[4]);
      fetch(form.action, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { if (!r.ok) throw new Error(String(r.status)); return r.json(); })
        .then(function () {
          form.removeAttribute('aria-busy');
          Array.prototype.forEach.call(form.querySelectorAll('div, button, .note'), function (el) { el.hidden = true; el.style.display = 'none'; });
          say(TEXT[5]);
        })
        .catch(function () {
          form.removeAttribute('aria-busy');
          say(TEXT[6]);
        });
    });
  });
})();
