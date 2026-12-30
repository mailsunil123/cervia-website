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

module.exports = router;
