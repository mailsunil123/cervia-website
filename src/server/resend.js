// Send email through Resend (https://resend.com), used when RESEND_API_KEY is set.
// Unlike the built-in Node.js Hosting gateway, Resend signs mail with DKIM for
// cervia.ai and shows every message's delivery status in its dashboard.

const RESEND_URL = 'https://api.resend.com/emails';
const REQUEST_TIMEOUT_MS = 15_000;

async function sendViaResend({ apiKey, from, to, replyTo, subject, text }) {
  let response;
  let body;
  try {
    response = await fetch(RESEND_URL, {
      method: 'POST',
      headers: { authorization: `Bearer ${apiKey}`, 'content-type': 'application/json' },
      body: JSON.stringify({ from, to: [to], reply_to: replyTo, subject, text }),
      signal: AbortSignal.timeout(REQUEST_TIMEOUT_MS),
    });
    body = await response.json().catch(() => ({}));
  } catch (err) {
    throw new Error(`resend unreachable: ${err && err.name === 'TimeoutError' ? 'timed out' : err.message}`);
  }
  if (!response.ok || !body.id) {
    // Resend error bodies look like { name, message, statusCode }; they never contain the key.
    throw new Error(`resend send failed: HTTP ${response.status} ${body.name || ''} ${body.message || ''}`.trim());
  }
  return { messageId: body.id };
}

module.exports = { sendViaResend };
