const express = require('express');
const path = require('path');
const { sendEmail } = require('./src/server/email');
const { sendViaResend } = require('./src/server/resend');

const app = express();
const port = process.env.PORT || 3000;

app.set('trust proxy', true);
app.use(express.json({ limit: '20kb' }));

// Simple in-memory rate limit for the contact form: 5 messages per visitor per 10 minutes.
const WINDOW_MS = 10 * 60 * 1000;
const MAX_PER_WINDOW = 5;
const hits = new Map();
function rateLimited(ip) {
  const now = Date.now();
  const recent = (hits.get(ip) || []).filter((t) => now - t < WINDOW_MS);
  recent.push(now);
  hits.set(ip, recent);
  if (hits.size > 5000) hits.clear();
  return recent.length > MAX_PER_WINDOW;
}

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const clean = (v, max) => (typeof v === 'string' ? v.trim().slice(0, max) : '');

app.post('/api/contact', async (req, res) => {
  const recipient = process.env.CONTACT_FORM_RECIPIENT_EMAIL;
  if (!recipient) {
    // Fail closed — sending to nowhere would silently drop submissions.
    console.error('email.contact_form.recipient_unset');
    return res.status(500).json({ error: 'Email recipient not configured' });
  }

  const body = req.body || {};
  // Honeypot: real visitors never fill the hidden "website" field.
  if (clean(body.website, 200)) return res.json({ success: true });

  if (rateLimited(req.ip || 'unknown')) {
    return res.status(429).json({ error: 'Too many messages. Please try again later.' });
  }

  const name = clean(body.name, 200);
  const email = clean(body.email, 200);
  const company = clean(body.company, 200);
  const message = clean(body.message, 5000);
  if (!name || !email || !message) {
    return res.status(400).json({ error: 'Please fill in your name, email and message.' });
  }
  if (!EMAIL_RE.test(email)) {
    return res.status(400).json({ error: 'Please enter a valid email address.' });
  }

  const mail = {
    to: recipient,
    replyTo: email, // reply goes straight to the visitor
    subject: `Website enquiry: ${name}${company ? ` (${company})` : ''}`.replace(/[\r\n]+/g, ' '),
    text: `New message from the cervia.ai contact form\n\nName: ${name}\nEmail: ${email}\nCompany: ${company || '-'}\n\n${message}`,
    // No html field: user input is never interpolated into HTML.
  };

  try {
    // Resend when its key is configured (DKIM-signed, delivery visible in its dashboard);
    // otherwise the built-in Node.js Hosting email gateway.
    const apiKey = process.env.RESEND_API_KEY;
    const provider = apiKey ? 'resend' : 'gateway';
    const { messageId } = apiKey
      ? await sendViaResend({
          apiKey,
          from: process.env.CONTACT_FORM_FROM_EMAIL || 'Cervia website <website@cervia.ai>',
          ...mail,
        })
      : await sendEmail(mail);
    // Logged for tracing in the hosting logs (search the provider's dashboard for this id).
    console.log('email.contact_form.sent', { provider, messageId, recipientDomain: recipient.split('@')[1] });
    res.json({ success: true });
  } catch (error) {
    console.error('email.send.failed', error);
    res.status(500).json({ error: 'Failed to send message' });
  }
});

app.use(express.static(path.join(__dirname, 'public')));
app.get('*', (req, res) => {
  res.sendFile(path.join(__dirname, 'public', 'index.html'));
});
app.listen(port);
