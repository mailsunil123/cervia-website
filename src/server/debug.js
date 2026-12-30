// TEMPORARY diagnostics: GET /api/debug/config
// Shows CONTACT_FORM_RECIPIENT_EMAIL exactly as the server sees it, flags hidden
// problems (spaces, quotes, invisible characters), lists the NAMES (never the
// values) of other settings, and checks whether the email gateway answers.
// Remove this file and its line in server.js once email is sorted.

const express = require('express');
const router = express.Router();

const KEY = 'CONTACT_FORM_RECIPIENT_EMAIL';

async function probe(url) {
  try {
    const r = await fetch(url, { signal: AbortSignal.timeout(3000) });
    return { reachable: true, status: r.status };
  } catch (err) {
    return { reachable: false, error: err.name === 'TimeoutError' ? 'timed out' : err.message };
  }
}

router.get('/config', async (req, res) => {
  const raw = process.env[KEY];
  const problems = [];
  if (raw === undefined) problems.push('not set');
  else {
    if (raw !== raw.trim()) problems.push('has spaces or line breaks at the start or end');
    if (/["'<>]/.test(raw)) problems.push('contains quote marks or angle brackets');
    if (/[^\x21-\x7e]/.test(raw.trim())) problems.push('contains invisible or non-standard characters');
    if (raw.includes(',') || raw.includes(';')) problems.push('contains a comma or semicolon (more than one address?)');
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(raw.trim())) problems.push('does not look like an email address');
  }

  const emailish = Object.keys(process.env)
    .filter((k) => /mail|smtp|contact|recipient|sender|from/i.test(k))
    .sort();

  res.set('cache-control', 'no-store').json({
    [KEY]: {
      set: raw !== undefined,
      value: raw ?? null,
      visible: raw === undefined ? null : JSON.stringify(raw), // shows hidden spaces/quotes
      length: raw === undefined ? 0 : raw.length,
      matchesSupportAddress: raw !== undefined && raw.trim().toLowerCase() === 'support@cervia.ai',
      problems,
    },
    emailRelatedSettingNames: emailish,
    allSettingNames: Object.keys(process.env).sort(),
    emailGateway: await probe('http://127.0.0.1:2525/'),
    node: process.version,
    checkedAt: new Date().toISOString(),
  });
});

// GET /api/debug/gateway  — ask the email gateway how it is set up.
//  1. GET a few likely status paths and report what answers.
//  2. POST a message with from: probe@example.invalid. A domain we can't own is
//     never verified, so the gateway should refuse it (400) WITHOUT sending, and
//     per GoDaddy's docs its error lists the app's verified sender domains.
//  3. Only with ?from=cervia: POST with from: support@cervia.ai. If cervia.ai is
//     verified this sends one real test email to support@cervia.ai; if not, the
//     gateway refuses it and says why.
// Raw gateway answers are shown on purpose (temporary diagnostics).
const GATEWAY = 'http://127.0.0.1:2525';
let lastGatewayCheck = 0;

async function call(method, path, payload) {
  try {
    const r = await fetch(GATEWAY + path, {
      method,
      headers: payload ? { 'content-type': 'application/json' } : undefined,
      body: payload ? JSON.stringify(payload) : undefined,
      signal: AbortSignal.timeout(10000),
    });
    const text = await r.text();
    let body = text.slice(0, 1500);
    try { body = JSON.parse(text); } catch (_) {}
    return { status: r.status, body };
  } catch (err) {
    return { error: err.name === 'TimeoutError' ? 'timed out' : err.message };
  }
}

router.get('/gateway', async (req, res) => {
  if (Date.now() - lastGatewayCheck < 60 * 1000) {
    return res.status(429).json({ error: 'Please wait a minute between gateway checks.' });
  }
  lastGatewayCheck = Date.now();

  const paths = ['/', '/health', '/healthz', '/status', '/api/email', '/api/email/status',
    '/api/email/config', '/api/email/domains', '/api/email/send'];
  const getProbes = {};
  for (const p of paths) getProbes[p] = await call('GET', p);

  const at = new Date().toISOString();
  const unverifiedSender = await call('POST', '/api/email/send', {
    to: ['support@cervia.ai'],
    from: 'probe@example.invalid',
    subject: `Gateway probe (unverified sender) ${at}`,
    text: 'If you receive this, the gateway did not check the sender domain.',
  });

  let cerviaSender = 'not run (add ?from=cervia to try sending from support@cervia.ai)';
  if (req.query.from === 'cervia') {
    cerviaSender = await call('POST', '/api/email/send', {
      to: ['support@cervia.ai'],
      from: 'support@cervia.ai',
      subject: `Gateway probe (from support@cervia.ai) ${at}`,
      text: 'Test sent by the cervia.ai website with an explicit cervia.ai sender.',
    });
  }

  console.log('debug.gateway_check', { at });
  res.set('cache-control', 'no-store').json({ checkedAt: at, getProbes, unverifiedSender, cerviaSender });
});

module.exports = router;
