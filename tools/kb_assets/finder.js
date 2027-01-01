// AI opportunity finder page script. Talks to POST /api/opportunity.
(function () {
  var form = document.getElementById('f-form');
  if (!form) return;
  var text = document.getElementById('f-text');
  var count = document.getElementById('f-count');
  var err = document.getElementById('f-error');
  var go = document.getElementById('f-go');
  var loading = document.getElementById('f-loading');
  var results = document.getElementById('f-results');
  var grid = document.getElementById('f-grid');
  var title = document.getElementById('f-title');

  function setCount() { count.textContent = text.value.length + ' / 500'; }
  text.addEventListener('input', function () { err.textContent = ''; setCount(); });
  setCount();
  document.querySelectorAll('.f-chip.ex').forEach(function (b) {
    b.addEventListener('click', function () { text.value = b.getAttribute('data-text'); setCount(); err.textContent = ''; text.focus(); });
  });
  document.querySelectorAll('.f-chip.area').forEach(function (b) {
    b.addEventListener('click', function () {
      b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') === 'true' ? 'false' : 'true');
      err.textContent = '';
    });
  });

  function el(tag, cls, txt) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (txt != null) n.textContent = txt;
    return n;
  }
  var FIT = { best: 'Best fit', strong: 'Strong fit', worth_a_look: 'Worth a look' };
  var ERR = {
    too_short: 'Add a sentence about your business first, or pick an example.',
    too_long: 'Please keep it to 500 characters.',
    visitor_limit: 'You’ve used the finder a few times in the last hour. Please try again later, or get in touch.',
    daily_limit: 'The finder is busy today. Please try again tomorrow, or get in touch.',
  };

  function card(rank, p) {
    var c = el('article', 'f-pick');
    var top = el('div', 'f-top');
    top.appendChild(el('span', 'f-rank', String(rank)));
    top.appendChild(el('span', 'f-badge', FIT[p.fit] || 'Worth a look'));
    c.appendChild(top);
    c.appendChild(el('h3', null, p.title));
    c.appendChild(el('p', null, p.why));
    var est = p.estimate;
    if (est.too_early) {
      c.appendChild(el('div', 'f-early', 'At your size this may not pay back quickly yet. Worth a conversation before building.'));
    } else {
      var dl = el('dl', 'f-nums');
      var a = el('div'); a.appendChild(el('dt', null, 'Time saved a month')); a.appendChild(el('dd', null, est.hours_low + '–' + est.hours_high + ' hours'));
      var b = el('div'); b.appendChild(el('dt', null, 'Rough payback'));
      b.appendChild(el('dd', null, est.payback_low && est.payback_high ? est.payback_low + '–' + est.payback_high + ' months' : 'Talk to us'));
      dl.appendChild(a); dl.appendChild(b); c.appendChild(dl);
    }
    var link = el('a', 'f-link', 'How it works →');
    link.href = p.url;
    c.appendChild(link);
    return c;
  }

  function ideaCard(idea) {
    var c = el('article', 'f-pick idea');
    var top = el('div', 'f-top');
    top.appendChild(el('span', 'f-badge', 'An idea for you'));
    c.appendChild(top);
    c.appendChild(el('h3', null, idea.title));
    c.appendChild(el('p', null, idea.why));
    c.appendChild(el('p', 'f-small', 'This isn’t one of our standard solutions yet, so we haven’t put numbers on it. We’d be glad to scope it with you.'));
    var link = el('a', 'f-link', 'Let’s scope it together →');
    link.href = '/#contact';
    c.appendChild(link);
    return c;
  }

  function recCard(rec) {
    var c = el('article', 'f-pick f-rec');
    var top = el('div', 'f-top');
    top.appendChild(el('span', 'f-badge', 'Our recommendation'));
    top.appendChild(el('span', 'f-service', rec.service));
    c.appendChild(top);
    c.appendChild(el('h3', null, rec.title));
    c.appendChild(el('p', null, rec.summary));
    var ol = el('ol', 'f-steps');
    rec.steps.forEach(function (s) { ol.appendChild(el('li', null, s)); });
    c.appendChild(ol);
    c.appendChild(el('p', 'f-small', 'AI-generated starting advice. We’d tailor it to your systems and team in a free call.'));
    var link = el('a', 'f-link', 'Talk to us about this →');
    link.href = '/#contact';
    c.appendChild(link);
    return c;
  }

  function show(data) {
    grid.innerHTML = '';
    var n = 0;
    (data.picks || []).forEach(function (p) { grid.appendChild(card(++n, p)); });
    if (data.recommendation) grid.insertBefore(recCard(data.recommendation), grid.firstChild);
    if (data.idea) grid.appendChild(ideaCard(data.idea));
    if (!n && !data.idea && !data.recommendation) {
      title.textContent = data.headline || 'We couldn’t match that to one of our solutions, but we’d be glad to talk it through.';
    } else {
      title.textContent = data.headline || (data.business ? 'Here’s where AI could help your ' + data.business + '.' : 'Here’s where AI could help your business.');
    }
    document.getElementById('f-est').hidden = !n;
    var note = document.getElementById('f-assumed');
    note.textContent = data.team_size_assumed && (data.picks || []).length
      ? 'You didn’t mention a team size, so these numbers assume about ' + data.team_size_assumed + ' staff.' : '';
    results.hidden = false;
    title.focus();
  }

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var areas = Array.prototype.map.call(document.querySelectorAll('.f-chip.area[aria-pressed="true"]'), function (b) { return b.getAttribute('data-area'); });
    var description = text.value.trim();
    if (description.length < 10 && !areas.length) { err.textContent = ERR.too_short; text.focus(); return; }
    go.disabled = true; results.hidden = true; loading.hidden = false; err.textContent = '';
    fetch('/api/opportunity', {
      method: 'POST',
      headers: { 'content-type': 'application/json', accept: 'application/json' },
      body: JSON.stringify({ description: description, areas: areas, website: document.getElementById('f-hp').value }),
    })
      .then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
      .then(function (x) {
        if (!x.ok) { err.textContent = ERR[x.d && x.d.error] || 'Something went wrong. Please try again.'; return; }
        show(x.d);
      })
      .catch(function () { err.textContent = 'Something went wrong. Please try again.'; })
      .then(function () { go.disabled = false; loading.hidden = true; });
  });

  document.getElementById('f-again').addEventListener('click', function () {
    results.hidden = true; text.focus(); window.scrollTo({ top: 0, behavior: 'smooth' });
  });
})();
