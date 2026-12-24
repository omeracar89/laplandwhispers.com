/* Muokkausnäkymä: teksti kirjoitetaan sivulla päälle, muutos tallentuu kantaan (kokoelma "edits").
   Yksi asiakirja per teksti tai kommentti. status "new" odottaa viemistä sivuille, "done" on jo viety. */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var pages = [], edits = {}, sent = {}, queue = {}, timers = {}, db = null;
  var view = { page: 'etusivu', lang: 'fi' };
  var NAMES = { etusivu: 'Etusivu', inari: 'Inari', tietosuoja: 'Tietosuoja' };
  var LOCAL = 'lw-edits';

  function say(t) { $('state').textContent = t; }
  function open(e) { return e && e.status === 'new'; }
  function keepLocal() { try { localStorage.setItem(LOCAL, JSON.stringify(edits)); } catch (e) {} }

  // ---------------------------------------------------------------- saving, one write at a time per item
  function save(id) {
    keepLocal(); list();
    if (!db) { say('Tallennettu vain tälle laitteelle'); return; }
    if (queue[id]) { queue[id] = 2; return; }
    queue[id] = 1; say('Tallennetaan…');
    var now = edits[id], ref = db.doc('edits/' + id);
    (now ? ref.set(now) : ref.delete()).then(function () {
      var again = queue[id] === 2; queue[id] = 0;
      if (again) save(id); else say('Tallennettu');
    }, function () {
      queue[id] = 0; say('Tallennus ei onnistunut. Yritetään uudelleen.');
      clearTimeout(timers[id]); timers[id] = setTimeout(function () { save(id); }, 5000);
    });
  }

  function change(el) {
    var id = el.dataset.id, text = el.textContent.replace(/\s+/g, ' ').trim(), old = el.dataset.old;
    if (text === old) { if (!edits[id]) return; delete edits[id]; }
    else edits[id] = { type: 'text', status: 'new', page: view.page, lang: view.lang, key: el.dataset.key, old: old, text: text, at: Date.now() };
    mark(el);
    each(id, function (o) { if (o !== el) { o.textContent = text; mark(o); } });
    clearTimeout(timers[id]); timers[id] = setTimeout(function () { save(id); }, 700);
  }

  function each(id, fn) { Array.prototype.forEach.call(document.querySelectorAll('.ed[data-id="' + id + '"]'), fn); }
  function mark(el) { el.classList.toggle('changed', !!open(edits[el.dataset.id])); }

  // ---------------------------------------------------------------- the page itself
  function show() {
    var row = pages.filter(function (p) { return p.page === view.page && p.lang === view.lang; })[0];
    if (!row) return;
    $('stage').innerHTML = row.html;           // our own file, built from the site
    $('stage').lang = view.lang;
    Array.prototype.forEach.call(document.querySelectorAll('.ed'), function (el) {
      el.dataset.old = el.textContent;
      el.contentEditable = 'true'; el.spellcheck = false;
      el.setAttribute('role', 'textbox'); el.setAttribute('aria-label', 'Muokkaa: ' + el.dataset.old.slice(0, 60));
    });
    Array.prototype.forEach.call(document.querySelectorAll('[data-note]'), function (block) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'say'; b.dataset.say = 'note-' + block.dataset.note;
      b.addEventListener('click', function () { note(b.dataset.say, block.dataset.what); });
      block.appendChild(b);
    });
    Array.prototype.forEach.call(document.querySelectorAll('.seg button'), function (b) {
      b.setAttribute('aria-pressed', String(b.dataset.page === view.page || b.dataset.lang === view.lang));
    });
    paint();
  }

  // Bring what is stored onto the page without touching the text being typed.
  function paint() {
    Array.prototype.forEach.call(document.querySelectorAll('.ed'), function (el) {
      if (el === document.activeElement) return;
      var e = edits[el.dataset.id], t = open(e) ? e.text : el.dataset.old;
      if (el.textContent !== t) el.textContent = t;
      mark(el);
    });
    Array.prototype.forEach.call(document.querySelectorAll('.say'), function (b) {
      var on = open(edits[b.dataset.say]);
      b.classList.toggle('on', !!on); b.textContent = on ? 'Kommentti lisätty' : 'Kommentoi';
    });
    list();
  }

  function list() {
    var ids = Object.keys(edits).filter(function (id) { return open(edits[id]); })
      .sort(function (a, b) { return (edits[b].at || 0) - (edits[a].at || 0); });
    $('count').textContent = ids.length;
    if ($('panel').hidden) return;
    var ul = $('list'); ul.textContent = '';
    if (!ids.length) { var none = document.createElement('li'); none.textContent = 'Ei vielä muutoksia.'; ul.appendChild(none); }
    ids.forEach(function (id) {
      var e = edits[id], li = document.createElement('li');
      var where = document.createElement('small');
      where.textContent = (NAMES[e.page] || '') + (e.type === 'note' ? ' · ' + e.what : e.lang === 'en' ? ' · englanti' : ' · suomi');
      li.appendChild(where);
      if (e.type === 'text') { var o = document.createElement('p'), d = document.createElement('del'); d.textContent = e.old; o.appendChild(d); li.appendChild(o); }
      var n = document.createElement('p'); n.textContent = e.text || '(poistettu)'; li.appendChild(n);
      var row = document.createElement('div');
      row.appendChild(button('Näytä', function () { go(id); }));
      row.appendChild(button('Peru', function () { clearTimeout(timers[id]); delete edits[id]; save(id); paint(); }));
      li.appendChild(row); ul.appendChild(li);
    });
  }
  function button(t, fn) { var b = document.createElement('button'); b.type = 'button'; b.textContent = t; b.addEventListener('click', fn); return b; }

  function go(id) {
    var e = edits[id]; if (!e) return;
    if (e.page !== view.page || (e.lang && e.lang !== view.lang)) { view.page = e.page; if (e.lang) view.lang = e.lang; show(); }
    if (window.innerWidth < 900) panel(false);
    var el = document.querySelector('[data-id="' + id + '"],[data-say="' + id + '"]');
    if (el) el.scrollIntoView({ block: 'center' });
  }

  function note(id, what) {
    var d = $('note'), t = $('note-text');
    $('note-what').textContent = what; t.value = open(edits[id]) ? edits[id].text : '';
    d.dataset.id = id; d.returnValue = ''; d.showModal(); t.focus();
  }
  $('note').querySelector('form').addEventListener('submit', function (ev) {
    ev.preventDefault();
    var d = $('note'), id = d.dataset.id, text = $('note-text').value.trim();
    if (text) edits[id] = { type: 'note', status: 'new', page: view.page, what: $('note-what').textContent, text: text, at: Date.now() };
    else delete edits[id];
    d.close(); save(id); paint();
  });
  $('note-cancel').addEventListener('click', function () { $('note').close(); });

  function panel(on) { $('panel').hidden = !on; $('open').setAttribute('aria-expanded', String(on)); if (on) { list(); $('close').focus(); } else $('open').focus(); }
  $('open').addEventListener('click', function () { panel($('panel').hidden); });
  $('close').addEventListener('click', function () { panel(false); });
  $('copy').addEventListener('click', function () {
    var out = Object.keys(edits).filter(function (i) { return open(edits[i]); }).map(function (i) {
      var e = edits[i];
      return e.type === 'note' ? NAMES[e.page] + ', ' + e.what + '\n' + e.text : NAMES[e.page] + ' (' + e.lang + ')\nVanha: ' + e.old + '\nUusi: ' + (e.text || '(poistettu)');
    }).join('\n\n');
    var done = function (t) { $('copy').textContent = t; setTimeout(function () { $('copy').textContent = 'Kopioi muutokset tekstinä'; }, 2500); };
    try { navigator.clipboard.writeText(out).then(function () { done('Kopioitu'); }, function () { done('Kopiointi ei onnistunut'); }); } catch (e) { done('Kopiointi ei onnistunut'); }
  });

  document.querySelector('.bar').addEventListener('click', function (ev) {
    var b = ev.target.closest('.seg button'); if (!b) return;
    if (document.activeElement && document.activeElement.blur) document.activeElement.blur();
    if (b.dataset.page) { view.page = b.dataset.page; window.scrollTo(0, 0); } else view.lang = b.dataset.lang;
    show();
  });

  var stage = $('stage');
  stage.addEventListener('input', function (ev) { var el = ev.target.closest('.ed'); if (el) change(el); });
  stage.addEventListener('focusout', function (ev) {
    var el = ev.target.closest && ev.target.closest('.ed'); if (!el) return;
    if (!el.textContent.trim()) el.textContent = '';
    setTimeout(paint, 0);
  });
  stage.addEventListener('keydown', function (ev) {
    var el = ev.target.closest('.ed'); if (!el) return;
    if (ev.key === 'Enter') { ev.preventDefault(); el.blur(); }
    if (ev.key === 'Escape') { el.textContent = el.dataset.old; change(el); el.blur(); }
  });
  stage.addEventListener('paste', function (ev) {
    if (!ev.target.closest('.ed')) return;
    ev.preventDefault();
    document.execCommand('insertText', false, (ev.clipboardData.getData('text/plain') || '').replace(/\s+/g, ' '));
  });
  stage.addEventListener('drop', function (ev) { if (ev.target.closest('.ed')) ev.preventDefault(); });

  // ---------------------------------------------------------------- start
  try { edits = JSON.parse(localStorage.getItem(LOCAL)) || {}; } catch (e) {}
  fetch('pages.json').then(function (r) { return r.json(); }).then(function (rows) { pages = rows; show(); })
    .catch(function () { stage.innerHTML = '<p class="wait">Sivua ei saatu auki. Lataa näkymä uudelleen.</p>'; });

  var connect = window.claude && window.claude.use ? window.claude.use('db') : Promise.resolve(null);
  var slow = setTimeout(function () { if (!db) say('Tallennus ei ole vielä yhteydessä. Muutokset säilyvät tällä laitteella.'); }, 10000);
  connect.then(function (d) {
    clearTimeout(slow);
    if (!d) { say('Tallennus ei ole käytössä. Muutokset säilyvät tällä laitteella.'); return; }
    db = d;
    var first = true;
    db.collection('edits').onSnapshot(function (snap) {
      if (snap.metadata && snap.metadata.fromCache) return;
      var next = {};
      snap.docs.forEach(function (s) { next[s.id] = s.data(); });
      if (first) {      // changes typed before the connection opened
        Object.keys(edits).forEach(function (id) {
          if (open(edits[id]) && (!next[id] || (edits[id].at || 0) > (next[id].at || 0))) sent[id] = edits[id];
        });
      }
      // what is being typed or saved right now wins over an older answer
      Object.keys(edits).forEach(function (id) { if (queue[id] || pending(id)) next[id] = edits[id]; });
      Object.keys(sent).forEach(function (id) { next[id] = sent[id]; });
      edits = next; keepLocal(); paint();
      if (first) { first = false; say('Klikkaa tekstiä ja kirjoita'); Object.keys(sent).forEach(save); sent = {}; }
    }, function () { say('Yhteys tallennukseen katkesi. Lataa näkymä uudelleen.'); });
  }, function () { say('Tallennus ei ole käytössä. Muutokset säilyvät tällä laitteella.'); });

  function pending(id) { var a = document.activeElement; return !!(a && a.dataset && a.dataset.id === id); }
})();
