// Test email: POST /api/test-email
//
// Sends GoDaddy's quickstart example email (text + HTML) through the Node.js
// Hosting email gateway, to CONTACT_FORM_RECIPIENT_EMAIL (or TEST_EMAIL_TO if
// set). The recipient is never taken from the request, and the endpoint allows
// at most 3 sends per hour, so it can't be used to send mail to anyone else.
// Returns the gateway's messageId so a missing email can be traced.

const express = require('express');
const { sendEmail } = require('./email');

const router = express.Router();

const MAX_PER_HOUR = 3;
let sends = [];

router.post('/', async (req, res) => {
  const to = process.env.TEST_EMAIL_TO || process.env.CONTACT_FORM_RECIPIENT_EMAIL;
  if (!to) return res.status(500).json({ success: false, error: 'Recipient not configured' });

  const now = Date.now();
  sends = sends.filter((t) => now - t < 60 * 60 * 1000);
  if (sends.length >= MAX_PER_HOUR) {
    return res.status(429).json({ success: false, error: 'Test limit reached (3 per hour). Try again later.' });
  }
  sends.push(now);

  const sentAt = new Date().toISOString();
  try {
    // GoDaddy's quickstart example, unchanged apart from the recipient and a timestamp.
    const { messageId } = await sendEmail({
      to,
      subject: `Welcome (cervia.ai test ${sentAt})`,
      text: 'Thanks for signing up!',
      html: '<p>Thanks for signing up!</p>',
    });
    console.log('test_email.sent', { messageId, at: sentAt, toDomain: to.split('@')[1] });
    return res.json({ success: true, messageId, sentAt, toDomain: to.split('@')[1] });
  } catch (err) {
    console.error('test_email.failed', { at: sentAt, reason: err.message });
    return res.status(502).json({ success: false, error: err.message, sentAt });
  }
});

module.exports = router;
