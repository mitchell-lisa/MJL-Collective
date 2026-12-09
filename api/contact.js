// Contact form handler. Two emails per real submission, via Resend:
//   1. A notification to Mitchell's inbox (must succeed).
//   2. A confirmation to the visitor (best effort).
// RESEND_API_KEY lives in the Vercel project, never in this repo.
// There is no separate CRM. The inbox is the record.

const site = {
  name: "MJL Collective",
  legalName: "Lets Link LLC, doing business as MJL Collective",
  domain: "mjlcollective.com",
  url: "https://www.mjlcollective.com",
  email: "mitchell@mjlcollective.com",
};

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const LOGO = `${site.url}/assets/mark-email.png`;

const AUDIENCES = {
  business: "Business",
  creator: "Creator",
  athlete: "Athlete",
  musician: "Musician",
  agency: "Agency or management",
  other: "Something else",
};

const INTERESTS = {
  preview: "Free website preview",
  website: "Website project",
  email: "Email marketing",
  newsletters: "Managed newsletter",
  affiliate: "Affiliate commerce",
  partnerships: "Brand partnerships",
  ongoing: "Ongoing management",
  agency: "Agency or roster",
  general: "General",
};

const LEGACY_DIVISIONS = {
  businesses: "Businesses",
  creators: "Creators",
  athletes: "Athletes",
  musicians: "Musicians",
  work: "Work",
};

const hits = new Map();
const WINDOW_MS = 15 * 60 * 1000;
const MAX_HITS = 8;

function clientIp(req) {
  const raw = req.headers["x-forwarded-for"] || req.headers["x-real-ip"] || "";
  const first = String(Array.isArray(raw) ? raw[0] : raw).split(",")[0].trim();
  return first || (req.socket && req.socket.remoteAddress) || "unknown";
}

function limited(ip) {
  const now = Date.now();
  const kept = (hits.get(ip) || []).filter((t) => now - t < WINDOW_MS);
  if (kept.length >= MAX_HITS) {
    hits.set(ip, kept);
    return true;
  }
  kept.push(now);
  hits.set(ip, kept);
  if (hits.size > 2000) hits.delete(hits.keys().next().value);
  return false;
}

function oneLine(s) {
  return String(s || "").replace(/[\r\n]+/g, " ").replace(/\s+/g, " ").trim();
}

function resend(key, payload) {
  return fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

const esc = (s) =>
  String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

function shell(inner) {
  return `<!DOCTYPE html>
<html><body style="margin:0;padding:0;background-color:#ebe6dc;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background-color:#ebe6dc;">
<tr><td align="center" style="padding:40px 16px;">
<table role="presentation" width="560" cellpadding="0" cellspacing="0" style="max-width:560px;width:100%;background-color:#f4f0e9;border:1px solid #d5cec2;">
<tr><td style="padding:36px 40px 40px 40px;font-family:Georgia,'Times New Roman',serif;color:#1c1a17;">
${inner}
</td></tr>
</table>
<table role="presentation" width="560" cellpadding="0" cellspacing="0" style="max-width:560px;width:100%;">
<tr><td style="padding:16px 8px;font-family:Helvetica,Arial,sans-serif;font-size:11px;letter-spacing:0.08em;color:#565047;">
&copy; 2026 ${esc(site.legalName)} &middot; <a href="${site.url}" style="color:#565047;">${site.domain}</a>
</td></tr>
</table>
</td></tr>
</table>
</body></html>`;
}

const logoImg = (width) =>
  `<img src="${LOGO}" width="${width}" alt="${esc(site.name)}" style="display:block;border:0;max-width:100%;height:auto;" />`;

function readBody(req) {
  if (req.body && typeof req.body === "object") return req.body;
  if (typeof req.body === "string" && req.body.trim()) {
    try { return JSON.parse(req.body); } catch { /* form encoded below */ }
    const params = new URLSearchParams(req.body);
    const data = {};
    for (const [k, v] of params.entries()) {
      if (data[k] === undefined) data[k] = v;
      else if (Array.isArray(data[k])) data[k].push(v);
      else data[k] = [data[k], v];
    }
    return data;
  }
  return null;
}

function field(data, k, max) {
  const v = data[k];
  if (typeof v !== "string") return "";
  return v.trim().slice(0, max);
}

function interestList(data) {
  const raw = data.interests !== undefined ? data.interests : data.interest;
  const parts = Array.isArray(raw) ? raw : typeof raw === "string" ? raw.split(",") : [];
  const out = [];
  for (const item of parts) {
    const key = oneLine(String(item)).toLowerCase();
    if (INTERESTS[key] && !out.includes(key)) out.push(key);
  }
  return out;
}

function rows(pairs) {
  return pairs.filter(([, v]) => v).map(([k, v]) => `<tr>
<td style="padding:7px 16px 7px 0;font-family:Helvetica,Arial,sans-serif;font-size:11px;letter-spacing:0.14em;color:#565047;vertical-align:top;white-space:nowrap;">${esc(k).toUpperCase()}</td>
<td style="padding:7px 0;font-size:15px;line-height:1.5;color:#1c1a17;">${esc(v)}</td>
</tr>`).join("");
}

module.exports = async function handler(req, res) {
  if (req.method !== "POST") {
    res.setHeader("Allow", "POST");
    return res.status(405).json({ error: "Method not allowed" });
  }
  const data = readBody(req);
  if (!data) return res.status(400).json({ error: "Bad request" });

  if (field(data, "company", 200)) return res.status(200).json({ ok: true });

  if (limited(clientIp(req))) {
    res.setHeader("Retry-After", "900");
    return res.status(429).json({ error: "Please wait a few minutes and try again." });
  }

  const from = `${site.name} <form@${site.domain}>`;
  const needKey = () => {
    const key = process.env.RESEND_API_KEY;
    if (!key) {
      res.status(500).json({ error: "Form not configured" });
      return "";
    }
    return key;
  };

  if (field(data, "kind", 20) === "preview" && interestList(data).length === 0) {
    const divisionKey = field(data, "division", 40).toLowerCase();
    const division = LEGACY_DIVISIONS[divisionKey];
    const name = oneLine(field(data, "name", 200));
    const email = oneLine(field(data, "email", 200));
    const handle = oneLine(field(data, "handle", 300));
    if (!division || !name || !handle || !EMAIL_RE.test(email)) {
      return res.status(400).json({ error: "Please add your name, a valid email, and your handle." });
    }
    const key = needKey();
    if (!key) return;
    const handleLabel = divisionKey === "businesses" ? "Website or Instagram" : "Instagram";
    const notifyHtml = shell(`
<div style="margin:0 0 28px 0;">${logoImg(104)}</div>
<p style="margin:0;font-family:Helvetica,Arial,sans-serif;font-size:11px;letter-spacing:0.16em;color:#565047;">PREVIEW REQUEST</p>
<h1 style="margin:10px 0 22px 0;font-size:26px;font-weight:normal;line-height:1.2;">${esc(division)}</h1>
<table role="presentation" cellpadding="0" cellspacing="0" style="border-top:1px solid #d5cec2;padding-top:6px;">${rows([["Division", division], ["Name", name], ["Email", email], [handleLabel, handle]])}</table>`);
    const notifyRes = await resend(key, {
      from,
      to: [site.email],
      reply_to: email,
      subject: `Preview request: ${division}, ${name}, ${email}, ${handle}`,
      html: notifyHtml,
      text: `Division: ${division}\nName: ${name}\nEmail: ${email}\n${handleLabel}: ${handle}\n`,
    });
    if (!notifyRes.ok) return res.status(502).json({ error: "Send failed" });
    return res.status(200).json({ ok: true });
  }

  const name = oneLine(field(data, "name", 200));
  const identity = oneLine(field(data, "identity", 200) || field(data, "business", 200));
  const email = oneLine(field(data, "email", 200));
  const link = oneLine(field(data, "link", 300));
  const phone = oneLine(field(data, "phone", 60));
  const message = field(data, "message", 4000);
  const audienceKey = field(data, "audience", 40).toLowerCase();
  const interests = interestList(data);
  const modern = interests.length > 0 || audienceKey || field(data, "identity", 200) || field(data, "link", 300);

  if (!name || !EMAIL_RE.test(email) || !message.trim()) {
    return res.status(400).json({ error: "Please add your name, a valid email, and a short message." });
  }

  if (modern) {
    if (!identity) return res.status(400).json({ error: "Please add the business or public name." });
    if (!AUDIENCES[audienceKey]) return res.status(400).json({ error: "Please choose who this is for." });
    if (!interests.length) return res.status(400).json({ error: "Please choose at least one interest." });
    if (interests.includes("preview") && !link) {
      return res.status(400).json({ error: "A website preview needs a website or social link." });
    }
  }

  const key = needKey();
  if (!key) return;

  const audience = AUDIENCES[audienceKey] || "";
  const interestLabels = interests.map((k) => INTERESTS[k]).join(", ");
  const firstName = name.split(/\s+/)[0];
  const msgHtml = esc(message).replace(/\n/g, "<br />");

  const notifyHtml = shell(`
<div style="margin:0 0 28px 0;">${logoImg(104)}</div>
<p style="margin:0;font-family:Helvetica,Arial,sans-serif;font-size:11px;letter-spacing:0.16em;color:#565047;">NEW INQUIRY</p>
<h1 style="margin:10px 0 22px 0;font-size:26px;font-weight:normal;line-height:1.2;">${esc(name)}${identity ? `, ${esc(identity)}` : ""}</h1>
<table role="presentation" cellpadding="0" cellspacing="0" style="border-top:1px solid #d5cec2;padding-top:6px;">${rows([
    ["Name", name],
    ["Identity", identity],
    ["Email", email],
    ["Website or social", link],
    ["Audience", audience],
    ["Interests", interestLabels],
    ["Phone", phone],
  ])}</table>
<div style="margin:22px 0 0 0;padding:16px 20px;border-left:2px solid #1c1a17;background-color:#ebe6dc;font-size:15px;line-height:1.6;">${msgHtml}</div>
<p style="margin:24px 0 0 0;font-family:Helvetica,Arial,sans-serif;font-size:12px;color:#565047;">Reply to this email to answer ${esc(firstName)} directly.</p>`);

  const subjectBits = [interestLabels || "Website inquiry", name];
  if (identity) subjectBits.push(identity);
  const notifyText = [
    `Name: ${name}`,
    identity && `Identity: ${identity}`,
    `Email: ${email}`,
    link && `Website or social: ${link}`,
    audience && `Audience: ${audience}`,
    interestLabels && `Interests: ${interestLabels}`,
    phone && `Phone: ${phone}`,
    "",
    message.trim(),
  ].filter((l) => l !== false && l !== "").join("\n");

  const notifyRes = await resend(key, {
    from,
    to: [site.email],
    reply_to: email,
    subject: subjectBits.join(", "),
    html: notifyHtml,
    text: notifyText,
  });
  if (!notifyRes.ok) return res.status(502).json({ error: "Send failed" });

  const previewLine = interests.includes("preview")
    ? " You asked for a website preview. I will send it when it is ready."
    : "";
  const confirmHtml = shell(`
<h1 style="margin:0 0 18px 0;font-size:28px;font-weight:normal;line-height:1.2;">Got your message, ${esc(firstName)}.</h1>
<p style="margin:0;font-size:16px;line-height:1.65;">It is in my inbox. I read every note myself, and I will write back.${esc(previewLine)}</p>
<div style="margin:24px 0 0 0;padding:16px 20px;border-left:2px solid #d5cec2;color:#565047;font-size:14px;line-height:1.6;">${msgHtml}</div>
<p style="margin:32px 0 0 0;font-size:16px;line-height:1.6;">Thank you,</p>
<p style="margin:14px 0 0 0;font-size:15px;line-height:1.5;">Mitchell Lisa</p>
<div style="margin:22px 0 0 0;">${logoImg(132)}</div>
<p style="margin:16px 0 0 0;font-family:Helvetica,Arial,sans-serif;font-size:12px;"><a href="${site.url}" style="color:#1c1a17;">${site.domain}</a></p>`);

  try {
    await resend(key, {
      from,
      to: [email],
      reply_to: site.email,
      subject: `${site.name} got your message`,
      html: confirmHtml,
      text: `Got your message, ${firstName}.\n\nIt is in my inbox. I read every note myself, and I will write back.${previewLine}\n\nThank you,\nMitchell Lisa\n${site.url}`,
    });
  } catch {
    // The inquiry is already delivered.
  }

  return res.status(200).json({ ok: true });
};
