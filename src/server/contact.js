// Contact form endpoint: POST /api/contact
//
// Accepts JSON (from the page script) or a normal form post (if JavaScript is
// off), validates it, and emails it to CONTACT_FORM_RECIPIENT_EMAIL through the
// GoDaddy Node.js Hosting email gateway. Replies go to the visitor via Reply-To.
//
// GET /api/contact/status reports whether the recipient is configured
// (true/false only, never the address) to help diagnose deployments.

const express = require('express');
const { sendEmail } = require('./email');

const router = express.Router();
router.use(express.json({ limit: '20kb' }));
router.use(express.urlencoded({ extended: false, limit: '20kb' }));

// Sender: the app's own address on GoDaddy's platform domain.
// Why not @cervia.ai: our Microsoft 365 mailbox has "Reject Direct Send" on, so
// it refuses mail with a cervia.ai sender that arrives from GoDaddy's servers
// (550 5.7.68 TenantInboundAttribution). The gateway permits this address (it is
// the app's platform-domain sender) and Microsoft accepts it. Hardcoded on
// purpose: GoDaddy requires an explicit sender to be a literal, never user input.
const FROM = 'umu71zvgjf@airoapp.ai';

const LIMITS = { name: 100, email: 254, company: 120, message: 5000 };
const EMAIL_RE = /^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]{2,}$/;

// At most 5 messages per visitor every 10 minutes.
const WINDOW_MS = 10 * 60 * 1000;
const MAX_PER_WINDOW = 5;
const recent = new Map();
function tooMany(ip) {
  const now = Date.now();
  const hits = (recent.get(ip) || []).filter((t) => now - t < WINDOW_MS);
  hits.push(now);
  recent.set(ip, hits);
  if (recent.size > 5000) recent.clear();
  return hits.length > MAX_PER_WINDOW;
}

const field = (body, key) =>
  typeof body[key] === 'string' ? body[key].replace(/\r\n/g, '\n').trim() : '';
const oneLine = (s) => s.replace(/[\r\n\t]+/g, ' ');

function wantsJson(req) {
  return req.is('application/json') || (req.get('accept') || '').includes('application/json');
}

function reply(req, res, status, payload) {
  if (wantsJson(req)) return res.status(status).json(payload);
  // Plain form post (no JavaScript): go back to the form with a result flag.
  return res.redirect(303, payload.success ? '/?sent=1#contact' : '/?sent=0#contact');
}

router.get('/status', (req, res) => {
  res.json({ recipientConfigured: Boolean(process.env.CONTACT_FORM_RECIPIENT_EMAIL) });
});

router.post('/', async (req, res) => {
  const body = req.body || {};

  // Honeypot: hidden field that people never fill in. Pretend success for bots.
  if (field(body, 'website')) return reply(req, res, 200, { success: true });

  const name = oneLine(field(body, 'name'));
  const email = oneLine(field(body, 'email'));
  const company = oneLine(field(body, 'company'));
  const message = field(body, 'message');

  if (!name || !email || !message) {
    return reply(req, res, 400, { success: false, error: 'Please fill in your name, email and message.' });
  }
  if (!EMAIL_RE.test(email) || email.length > LIMITS.email) {
    return reply(req, res, 400, { success: false, error: 'Please enter a valid email address.' });
  }
  if (name.length > LIMITS.name || company.length > LIMITS.company || message.length > LIMITS.message) {
    return reply(req, res, 400, { success: false, error: 'Your message is too long. Please shorten it and try again.' });
  }
  if (tooMany(req.ip || 'unknown')) {
    return reply(req, res, 429, { success: false, error: 'Too many messages. Please try again in a few minutes.' });
  }

  const recipient = process.env.CONTACT_FORM_RECIPIENT_EMAIL;
  if (!recipient) {
    // Fail closed: never accept a message that would go nowhere.
    console.error('contact.recipient_unset');
    return reply(req, res, 500, { success: false, error: 'not_configured' });
  }

  const subject = `Website enquiry from ${name}${company ? ` (${company})` : ''}`;
  const text = [
    'New message from the cervia.ai contact form',
    '',
    `Name:    ${name}`,
    `Email:   ${email}`,
    `Company: ${company || '-'}`,
    '',
    message,
    '',
    '--',
    'Reply to this email to answer the visitor directly.',
  ].join('\n');

  try {
    // No HTML body: visitor input is never placed into HTML.
    const { messageId } = await sendEmail({ from: FROM, to: recipient, replyTo: email, subject, text });
    console.log('contact.sent', { messageId, at: new Date().toISOString(), toDomain: recipient.split('@')[1] });
    return reply(req, res, 200, { success: true });
  } catch (err) {
    // Log the gateway's reason server-side only; visitors get a generic message.
    console.error('contact.send_failed', { at: new Date().toISOString(), reason: err.message });
    return reply(req, res, 502, { success: false, error: 'send_failed' });
  }
});

module.exports = router;
