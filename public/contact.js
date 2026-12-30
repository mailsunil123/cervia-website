// Cervia contact form: sends the form to /api/contact and shows the result.
// Without JavaScript the form still posts normally and the server redirects back.
(function () {
  var form = document.getElementById('contact-form');
  if (!form) return;
  var button = document.getElementById('contact-submit');
  var status = document.getElementById('contact-status');
  var EMAIL = 'support@cervia.ai';
  var FALLBACK = 'Sorry, we couldn\u2019t send your message. Please email us at ' + EMAIL + '.';

  function show(ok, text) {
    status.hidden = false;
    status.style.background = ok ? '#E8F6EE' : '#FDECEC';
    status.style.color = ok ? '#14532D' : '#7F1D1D';
    status.textContent = '';
    // Make the support address clickable wherever it appears.
    text.split(EMAIL).forEach(function (part, i, all) {
      status.appendChild(document.createTextNode(part));
      if (i < all.length - 1) {
        var a = document.createElement('a');
        a.href = 'mailto:' + EMAIL + '?subject=Enquiry%20from%20cervia.ai';
        a.textContent = EMAIL;
        a.style.cssText = 'color:inherit;font-weight:600;text-decoration:underline';
        status.appendChild(a);
      }
    });
  }

  function busy(on) {
    button.disabled = on;
    button.style.opacity = on ? '0.6' : '';
    button.textContent = on ? 'Sending\u2026' : 'Send message';
  }

  // Result of a no-JavaScript post (?sent=1 or ?sent=0).
  var sent = new URLSearchParams(location.search).get('sent');
  if (sent === '1') show(true, 'Thanks! Your message has been sent. We\u2019ll reply within one business day.');
  if (sent === '0') show(false, FALLBACK);

  form.addEventListener('submit', async function (e) {
    e.preventDefault();
    var f = form.elements;
    var data = {
      name: f.name.value.trim(),
      email: f.email.value.trim(),
      company: f.company.value.trim(),
      message: f.message.value.trim(),
      website: f.website.value
    };
    if (!data.name || !data.email || !data.message) {
      return show(false, 'Please fill in your name, email and message.');
    }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(data.email)) {
      return show(false, 'Please enter a valid email address.');
    }
    busy(true);
    try {
      var res = await fetch('/api/contact', {
        method: 'POST',
        headers: { 'content-type': 'application/json', accept: 'application/json' },
        body: JSON.stringify(data)
      });
      var result = {};
      try { result = await res.json(); } catch (_) {}
      if (res.ok && result.success) {
        form.reset();
        show(true, 'Thanks! Your message has been sent. We\u2019ll reply within one business day.');
      } else if (res.status === 400 || res.status === 429) {
        show(false, result.error || 'Please check the form and try again.');
      } else {
        show(false, FALLBACK);
      }
    } catch (_) {
      show(false, FALLBACK);
    } finally {
      busy(false);
    }
  });
})();
