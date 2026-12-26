const RESEND_API_URL = 'https://api.resend.com/emails';
const DEFAULT_FROM_EMAIL = 'IEEE SB MBITS <noreply@ieeembits.com>';
const DEFAULT_TO_EMAILS = 'ieeesbmbits@gmail.com,ieeesbmbits@mbits.ac.in';

const JSON_HEADERS = {
  'Content-Type': 'application/json; charset=utf-8',
  'Cache-Control': 'no-store',
};

function jsonResponse(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: JSON_HEADERS,
  });
}

function escapeHtml(value) {
  return String(value ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function sanitizeHeaderValue(value) {
  return String(value ?? '').replace(/[\r\n]+/g, ' ').trim();
}

function isValidEmail(email) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
}

function parseEmailList(raw) {
  if (!raw) return [];
  return raw
    .split(',')
    .map((entry) => sanitizeHeaderValue(entry))
    .filter((entry) => isValidEmail(entry));
}

function formatIstTimestamp(date = new Date()) {
  try {
    return (
      new Intl.DateTimeFormat('en-US', {
        timeZone: 'Asia/Kolkata',
        month: 'long',
        day: '2-digit',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit',
        hour12: true,
      }).format(date) + ' IST'
    );
  } catch {
    return date.toISOString();
  }
}

function createTeamNotificationHtml({ fullName, phone, email, department, semester, message }) {
  const safeName = escapeHtml(fullName);
  const safePhone = escapeHtml(phone);
  const safeEmail = escapeHtml(email);
  const safeDepartment = escapeHtml(department);
  const safeSemester = escapeHtml(semester);
  const safeMessage = escapeHtml(message).replace(/\r?\n/g, '<br>');
  const timestampStr = escapeHtml(formatIstTimestamp());

  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>New Support Request - IEEE SB MBITS</title>
<style>
  body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f1f5f9; margin: 0; padding: 30px 15px; color: #1e293b; line-height: 1.6; }
  .email-container { max-width: 620px; margin: 0 auto; background: #ffffff; border-radius: 8px; overflow: hidden; box-shadow: 0 10px 25px rgba(0, 0, 0, 0.06); border: 1px solid #cbd5e1; }
  .header-bar { background-color: #003366; padding: 28px 32px; text-align: left; border-bottom: 4px solid #005696; }
  .header-title { color: #ffffff; font-size: 20px; font-weight: 700; margin: 0; letter-spacing: 0.4px; }
  .header-subtitle { color: #cbd5e1; font-size: 12px; margin: 6px 0 0 0; text-transform: uppercase; letter-spacing: 1.2px; font-weight: 600; }
  .body-content { padding: 32px; background-color: #ffffff; }
  .intro-text { font-size: 15px; color: #334155; margin: 0 0 22px 0; }
  .details-table { width: 100%; border-collapse: collapse; margin-bottom: 26px; border: 1px solid #cbd5e1; }
  .details-table th { background-color: #f8fafc; padding: 12px 16px; text-align: left; font-size: 11px; font-weight: 700; color: #005696; text-transform: uppercase; letter-spacing: 1px; border-bottom: 2px solid #cbd5e1; }
  .details-table td { padding: 12px 16px; border-bottom: 1px solid #e2e8f0; font-size: 14px; }
  .details-table tr:last-child td { border-bottom: none; }
  .label-col { font-weight: 700; color: #475569; background-color: #f8fafc; width: 34%; text-transform: uppercase; font-size: 11px; letter-spacing: 0.5px; }
  .value-col { color: #0f172a; font-weight: 600; }
  .inquiry-card { background-color: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #005696; border-radius: 6px; padding: 18px 20px; margin-bottom: 26px; }
  .inquiry-header { font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; color: #005696; margin-bottom: 8px; }
  .inquiry-text { font-size: 14px; color: #1e293b; margin: 0; line-height: 1.7; }
  .cta-wrapper { text-align: center; margin: 20px 0 6px 0; }
  .btn-primary { display: inline-block; background-color: #005696; color: #ffffff !important; font-weight: 600; font-size: 14px; padding: 12px 28px; border-radius: 6px; text-decoration: none; }
  .footer-bar { background-color: #0f172a; color: #94a3b8; padding: 20px 32px; text-align: center; font-size: 12px; }
</style>
</head>
<body>
  <div class="email-container">
    <div class="header-bar">
      <h1 class="header-title">New Support Request Submission</h1>
      <div class="header-subtitle">IEEE SB MBITS Website &bull; ${timestampStr}</div>
    </div>
    <div class="body-content">
      <p class="intro-text">A visitor submitted the Support Request form on <strong>ieeembits.com</strong>. You can reply directly to this email to respond to <strong>${safeName}</strong>.</p>

      <table class="details-table">
        <thead>
          <tr>
            <th colspan="2">Submitted Details</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td class="label-col">Full Name</td>
            <td class="value-col">${safeName}</td>
          </tr>
          <tr>
            <td class="label-col">Email Address</td>
            <td class="value-col"><a href="mailto:${safeEmail}" style="color: #005696; text-decoration: none; font-weight: 700;">${safeEmail}</a></td>
          </tr>
          <tr>
            <td class="label-col">Phone Number</td>
            <td class="value-col"><a href="tel:${safePhone}" style="color: #005696; text-decoration: none; font-weight: 700;">${safePhone}</a></td>
          </tr>
          <tr>
            <td class="label-col">Department</td>
            <td class="value-col">${safeDepartment}</td>
          </tr>
          <tr>
            <td class="label-col">Semester</td>
            <td class="value-col">${safeSemester}</td>
          </tr>
        </tbody>
      </table>

      <div class="inquiry-card">
        <div class="inquiry-header">Query / Message</div>
        <div class="inquiry-text">${safeMessage}</div>
      </div>

      <div class="cta-wrapper">
        <a href="mailto:${safeEmail}" class="btn-primary">Reply to ${safeName} &rarr;</a>
      </div>
    </div>
    <div class="footer-bar">
      Sent automatically from the IEEE SB MBITS Support Request form.
    </div>
  </div>
</body>
</html>`;
}

export async function onRequestOptions() {
  return new Response(null, {
    status: 204,
    headers: {
      'Access-Control-Allow-Methods': 'POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
    },
  });
}

export async function onRequestPost(context) {
  const { request, env } = context;

  if (!env.RESEND_API_KEY) {
    console.error('[ERROR] RESEND_API_KEY is not configured in Cloudflare Pages environment variables.');
    return jsonResponse(
      { success: false, error: 'Email service is not configured on the server.' },
      500
    );
  }

  let data;
  try {
    data = await request.json();
  } catch {
    return jsonResponse({ success: false, error: 'Invalid JSON request body.' }, 400);
  }

  const fullName = sanitizeHeaderValue(data?.fullName);
  const phone = sanitizeHeaderValue(data?.phone);
  const email = sanitizeHeaderValue(data?.email);
  const department = sanitizeHeaderValue(data?.department);
  const semester = sanitizeHeaderValue(data?.semester);
  const message = String(data?.message ?? '').trim() || 'No message query provided.';

  if (!fullName || !phone || !email || !department || !semester) {
    return jsonResponse(
      { success: false, error: 'Please fill in all required fields.' },
      400
    );
  }

  if (!/^[0-9]{10}$/.test(phone)) {
    return jsonResponse(
      { success: false, error: 'Please enter a valid 10-digit phone number.' },
      400
    );
  }

  if (!isValidEmail(email)) {
    return jsonResponse(
      { success: false, error: 'Please enter a valid email address.' },
      400
    );
  }

  const fromEmail = sanitizeHeaderValue(env.RESEND_FROM_EMAIL || DEFAULT_FROM_EMAIL);
  const toList = parseEmailList(env.TO_EMAILS || DEFAULT_TO_EMAILS);

  if (toList.length === 0) {
    console.error('[ERROR] No valid recipient email configured in TO_EMAILS.');
    return jsonResponse(
      { success: false, error: 'No recipient email address is configured.' },
      500
    );
  }

  const plainText = [
    'New Support Request Submission - IEEE SB MBITS',
    '',
    `Full Name: ${fullName}`,
    `Email: ${email}`,
    `Phone: ${phone}`,
    `Department: ${department}`,
    `Semester: ${semester}`,
    '',
    'Query / Message:',
    message,
    '',
    `Submitted at: ${formatIstTimestamp()}`,
  ].join('\n');

  const htmlContent = createTeamNotificationHtml({
    fullName,
    phone,
    email,
    department,
    semester,
    message,
  });

  const payload = {
    from: fromEmail,
    to: toList,
    reply_to: email,
    subject: `New Support Request: ${fullName} (${department} - ${semester})`,
    text: plainText,
    html: htmlContent,
  };

  try {
    const resendResponse = await fetch(RESEND_API_URL, {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${env.RESEND_API_KEY}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(payload),
    });

    const resultText = await resendResponse.text();
    let resultData = null;
    try {
      resultData = resultText ? JSON.parse(resultText) : null;
    } catch {
      resultData = null;
    }

    if (!resendResponse.ok) {
      console.error('[ERROR] Resend API error:', resendResponse.status, resultText);
      const apiError = resultData?.message || resultData?.error || 'Failed to send email.';
      return jsonResponse({ success: false, error: apiError }, 502);
    }

    return jsonResponse({
      success: true,
      message: 'Support request sent to IEEE MBITS team!',
      id: resultData?.id ?? null,
    });
  } catch (err) {
    console.error('[ERROR] Failed to call Resend API:', err);
    return jsonResponse(
      { success: false, error: 'Failed to reach email service.' },
      502
    );
  }
}
