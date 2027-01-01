// Cervia knowledge base: search, collapsed menu on phones, "On this page" highlighting.
(function () {
  var INDEX_URL = '/knowledge-base/search-index.json';
  var indexPromise = null;
  function loadIndex() {
    if (!indexPromise) {
      indexPromise = fetch(INDEX_URL).then(function (r) { return r.json(); })
        .then(function (items) {
          return items.map(function (it) {
            it._title = it.title.toLowerCase();
            it._meta = (it.topic + ' ' + it.section + ' ' + it.summary).toLowerCase();
            it._text = it.text.toLowerCase();
            return it;
          });
        })
        .catch(function () { indexPromise = null; return []; });
    }
    return indexPromise;
  }

  function esc(s) { return s.replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function mark(text, words) {
    var out = esc(text);
    words.forEach(function (w) {
      if (w.length < 2) return;
      out = out.replace(new RegExp('(' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig'), '<mark>$1</mark>');
    });
    return out;
  }
  function snippet(it, words) {
    var i = -1;
    for (var k = 0; k < words.length && i < 0; k++) i = it._text.indexOf(words[k]);
    if (i < 0 || it._title.indexOf(words[0]) >= 0) return it.summary;
    var start = Math.max(0, i - 60);
    return (start > 0 ? '…' : '') + it.text.slice(start, start + 160).trim() + '…';
  }
  function search(items, q) {
    var words = q.toLowerCase().split(/\s+/).filter(Boolean);
    if (!words.length) return { words: words, hits: [] };
    var hits = [];
    items.forEach(function (it) {
      var score = 0;
      for (var k = 0; k < words.length; k++) {
        var w = words[k], s = 0;
        if (it._title.indexOf(w) >= 0) s += it._title.indexOf(w) === 0 ? 12 : 8;
        if (it._meta.indexOf(w) >= 0) s += 4;
        if (it._text.indexOf(w) >= 0) s += 1;
        if (!s) return; // every word must match somewhere
        score += s;
      }
      hits.push({ it: it, score: score });
    });
    hits.sort(function (a, b) { return b.score - a.score || a.it.title.localeCompare(b.it.title); });
    return { words: words, hits: hits.slice(0, 8) };
  }

  Array.prototype.forEach.call(document.querySelectorAll('[data-kb-search]'), function (input) {
    var box = input.parentNode;
    var list = box.querySelector('.kb-results');
    var active = -1;
    function close() { list.hidden = true; input.setAttribute('aria-expanded', 'false'); active = -1; }
    function setActive(i) {
      var opts = list.querySelectorAll('.kb-result');
      if (!opts.length) return;
      active = (i + opts.length) % opts.length;
      Array.prototype.forEach.call(opts, function (o, j) { o.setAttribute('aria-selected', j === active ? 'true' : 'false'); });
      opts[active].scrollIntoView({ block: 'nearest' });
      input.setAttribute('aria-activedescendant', opts[active].id);
    }
    function run() {
      var q = input.value.trim();
      if (!q) return close();
      loadIndex().then(function (items) {
        if (input.value.trim() !== q) return;
        var r = search(items, q);
        if (!r.hits.length) {
          list.innerHTML = '<div class="kb-empty-result">No articles match “' + esc(q) + '”. Try another word, or <a href="/#contact" style="color:#2B4DE0;font-weight:600">ask us directly</a>.</div>';
        } else {
          list.innerHTML = r.hits.map(function (h, j) {
            var it = h.it;
            return '<a class="kb-result" role="option" aria-selected="false" id="' + list.id + '-' + j + '" href="' + it.url + '">' +
              '<span class="r-where">' + esc(it.topic) + ' · ' + esc(it.section) + '</span>' +
              '<span class="r-title">' + mark(it.title, r.words) + '</span>' +
              '<span class="r-snip">' + mark(snippet(it, r.words), r.words) + '</span></a>';
          }).join('');
        }
        list.hidden = false; input.setAttribute('aria-expanded', 'true'); active = -1;
      });
    }
    input.addEventListener('focus', loadIndex);
    input.addEventListener('input', run);
    input.addEventListener('keydown', function (ev) {
      if (ev.key === 'ArrowDown') { ev.preventDefault(); if (list.hidden) run(); setActive(active + 1); }
      else if (ev.key === 'ArrowUp') { ev.preventDefault(); setActive(active - 1); }
      else if (ev.key === 'Enter') {
        var opts = list.querySelectorAll('.kb-result');
        var pick = opts[active >= 0 ? active : 0];
        if (pick && !list.hidden) { ev.preventDefault(); location.href = pick.getAttribute('href'); }
      } else if (ev.key === 'Escape') { input.value = ''; close(); }
    });
    document.addEventListener('click', function (ev) { if (!box.contains(ev.target)) close(); });
  });

  // "/" focuses the search box, like many docs sites.
  document.addEventListener('keydown', function (ev) {
    var t = ev.target;
    if (ev.key !== '/' || ev.metaKey || ev.ctrlKey || /INPUT|TEXTAREA|SELECT/.test(t.tagName) || t.isContentEditable) return;
    var input = document.querySelector('[data-kb-search]');
    if (input) { ev.preventDefault(); input.focus(); }
  });

  // Side menu: open on desktop, collapsed on phones (it sits above the article there).
  var details = document.querySelector('.side-details');
  if (details && window.matchMedia('(max-width: 900px)').matches) details.open = false;

  // "On this page": highlight the section being read.
  var tocLinks = document.querySelectorAll('.toc a');
  if (tocLinks.length && 'IntersectionObserver' in window) {
    var byId = {};
    Array.prototype.forEach.call(tocLinks, function (a) { byId[a.getAttribute('href').slice(1)] = a; });
    var heads = Array.prototype.filter.call(document.querySelectorAll('.prose h2[id]'), function (h) { return byId[h.id]; });
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          Array.prototype.forEach.call(tocLinks, function (a) { a.classList.remove('is-active'); });
          byId[en.target.id].classList.add('is-active');
        }
      });
    }, { rootMargin: '-80px 0px -70% 0px' });
    heads.forEach(function (h) { obs.observe(h); });
  }
})();

// Phone menu in the site header.
(function () {
  var b = document.querySelector('.menu-btn');
  var m = b && document.getElementById(b.getAttribute('aria-controls'));
  if (!m) return;
  function set(open) { m.classList.toggle('open', open); b.setAttribute('aria-expanded', open ? 'true' : 'false'); }
  b.addEventListener('click', function () { set(!m.classList.contains('open')); });
  m.addEventListener('click', function (e) { if (e.target.closest('a')) set(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && m.classList.contains('open')) { set(false); b.focus(); } });
})();
