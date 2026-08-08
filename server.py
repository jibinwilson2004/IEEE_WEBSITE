import http.server
import socketserver
import json
import smtplib
from email.message import EmailMessage
import os
import datetime

PORT = 8080
SENDER_EMAIL = "ieeesbmbits@gmail.com"
APP_PASSWORD = "hopfmpyjnuxmpcde"
PDF_FILE_NAME = "join.pdf"

def create_admin_html_email(full_name, phone, user_email, department, semester, user_message):
    timestamp_str = datetime.datetime.now().strftime("%B %d, %Y at %I:%M %p IST")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>IEEE Support Request Notification</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f1f5f9; margin: 0; padding: 30px 15px; color: #1e293b; line-height: 1.6; }}
  .email-container {{ max-width: 620px; margin: 0 auto; background: #ffffff; border-radius: 8px; overflow: hidden; box-shadow: 0 10px 25px rgba(0, 0, 0, 0.06); border: 1px solid #cbd5e1; }}
  .header-bar {{ background-color: #003366; padding: 28px 32px; text-align: left; border-bottom: 4px solid #005696; }}
  .header-title {{ color: #ffffff; font-size: 21px; font-weight: 700; margin: 0; letter-spacing: 0.5px; text-transform: uppercase; }}
  .header-subtitle {{ color: #94a3b8; font-size: 12px; margin: 5px 0 0 0; text-transform: uppercase; letter-spacing: 1.5px; font-weight: 600; }}
  .body-content {{ padding: 36px 32px; background-color: #ffffff; }}
  
  .badge-tag {{ display: inline-block; background-color: #eff6ff; color: #1d4ed8; font-size: 11px; font-weight: 700; padding: 6px 14px; border-radius: 4px; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 22px; border: 1px solid #bfdbfe; }}
  
  .details-table {{ width: 100%; border-collapse: collapse; margin-bottom: 28px; border-radius: 6px; overflow: hidden; border: 1px solid #cbd5e1; }}
  .details-table th {{ background-color: #f8fafc; padding: 12px 18px; text-align: left; font-size: 12px; font-weight: 700; color: #005696; text-transform: uppercase; letter-spacing: 1px; border-bottom: 2px solid #cbd5e1; }}
  .details-table td {{ padding: 13px 18px; border-bottom: 1px solid #e2e8f0; font-size: 14px; }}
  .details-table tr:last-child td {{ border-bottom: none; }}
  .label-col {{ font-weight: 700; color: #475569; background-color: #f8fafc; width: 34%; text-transform: uppercase; font-size: 11px; letter-spacing: 0.5px; }}
  .value-col {{ color: #0f172a; font-weight: 600; }}

  .inquiry-card {{ background-color: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #005696; border-radius: 6px; padding: 22px; margin-top: 20px; }}
  .inquiry-meta {{ font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; color: #005696; margin-bottom: 12px; border-bottom: 1px solid #e2e8f0; padding-bottom: 8px; display: flex; justify-content: space-between; }}
  .inquiry-title {{ font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; color: #334155; margin-bottom: 8px; }}
  .inquiry-text {{ font-size: 14px; color: #0f172a; margin: 0; white-space: pre-wrap; line-height: 1.7; background: #ffffff; padding: 14px 16px; border: 1px solid #e2e8f0; border-radius: 4px; }}

  .footer-bar {{ background-color: #0f172a; color: #94a3b8; padding: 22px 32px; text-align: center; font-size: 12px; border-top: 1px solid #1e293b; }}
</style>
</head>
<body>
  <div class="email-container">
    <div class="header-bar">
      <h1 class="header-title">IEEE SB MBITS</h1>
      <div class="header-subtitle">Executive Committee Support Notification</div>
    </div>
    <div class="body-content">
      <div class="badge-tag">&bull; OFFICIAL FORM SUBMISSION LOG</div>
      
      <table class="details-table">
        <thead>
          <tr>
            <th colspan="2">OFFICIAL FORM SUBMISSION LOG &bull; {timestamp_str}</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td class="label-col">Full Name</td>
            <td class="value-col"><strong>{full_name}</strong></td>
          </tr>
          <tr>
            <td class="label-col">Email Address</td>
            <td class="value-col"><a href="mailto:{user_email}" style="color: #005696; text-decoration: none; font-weight: 700;">{user_email}</a></td>
          </tr>
          <tr>
            <td class="label-col">Contact Phone</td>
            <td class="value-col"><a href="tel:{phone}" style="color: #005696; text-decoration: none; font-weight: 700;">{phone}</a></td>
          </tr>
          <tr>
            <td class="label-col">Department</td>
            <td class="value-col">{department}</td>
          </tr>
          <tr>
            <td class="label-col">Semester</td>
            <td class="value-col">{semester}</td>
          </tr>
        </tbody>
      </table>

      <div class="inquiry-card">
        <div class="inquiry-meta">
          <span>SUBMITTED QUERY MESSAGE</span>
          <span style="color: #64748b; font-weight: 600;">STATUS: PENDING REVIEW</span>
        </div>
        <div class="inquiry-text">{user_message}</div>
      </div>
    </div>
    <div class="footer-bar">
      IEEE MBITS Student Branch &bull; Executive Portal Notification System
    </div>
  </div>
</body>
</html>"""

def create_user_html_email(full_name, phone, user_email, department, semester, user_message):
    timestamp_str = datetime.datetime.now().strftime("%B %d, %Y at %I:%M %p IST")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>IEEE SB MBITS - Support Confirmation</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f1f5f9; margin: 0; padding: 30px 15px; color: #1e293b; line-height: 1.6; }}
  .email-container {{ max-width: 620px; margin: 0 auto; background: #ffffff; border-radius: 8px; overflow: hidden; box-shadow: 0 10px 25px rgba(0, 0, 0, 0.06); border: 1px solid #cbd5e1; }}
  .header-bar {{ background-color: #003366; padding: 32px; text-align: left; border-bottom: 4px solid #005696; }}
  .header-title {{ color: #ffffff; font-size: 22px; font-weight: 700; margin: 0; letter-spacing: 0.5px; }}
  .header-subtitle {{ color: #94a3b8; font-size: 12px; margin: 5px 0 0 0; text-transform: uppercase; letter-spacing: 1.5px; font-weight: 600; }}
  .body-content {{ padding: 36px 32px; background-color: #ffffff; }}
  
  .greeting {{ font-size: 19px; font-weight: 700; color: #003366; margin-bottom: 16px; }}
  .intro-text {{ font-size: 15px; color: #334155; margin-bottom: 26px; line-height: 1.7; }}
  .notice-banner {{ background-color: #eff6ff; border: 1px solid #bfdbfe; border-left: 4px solid #2563eb; border-radius: 6px; padding: 16px 18px; font-size: 14px; color: #1e40af; font-weight: 600; margin-bottom: 28px; line-height: 1.6; }}

  .details-table {{ width: 100%; border-collapse: collapse; margin-bottom: 28px; border-radius: 6px; overflow: hidden; border: 1px solid #cbd5e1; }}
  .details-table th {{ background-color: #f8fafc; padding: 12px 18px; text-align: left; font-size: 12px; font-weight: 700; color: #005696; text-transform: uppercase; letter-spacing: 1px; border-bottom: 2px solid #cbd5e1; }}
  .details-table td {{ padding: 13px 18px; border-bottom: 1px solid #e2e8f0; font-size: 14px; }}
  .details-table tr:last-child td {{ border-bottom: none; }}
  .label-col {{ font-weight: 700; color: #475569; background-color: #f8fafc; width: 34%; text-transform: uppercase; font-size: 11px; letter-spacing: 0.5px; }}
  .value-col {{ color: #0f172a; font-weight: 600; }}

  .inquiry-card {{ background-color: #ffffff; border: 1px solid #cbd5e1; border-left: 4px solid #005696; border-radius: 6px; padding: 22px; margin-bottom: 28px; box-shadow: 0 2px 6px rgba(0,0,0,0.02); }}
  .inquiry-header {{ font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; color: #005696; margin-bottom: 10px; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #f1f5f9; padding-bottom: 6px; }}
  .inquiry-text {{ font-size: 14px; color: #334155; margin: 0; line-height: 1.7; background-color: #f8fafc; padding: 14px 16px; border-radius: 4px; border: 1px solid #e2e8f0; font-style: normal; }}

  .pdf-card {{ background-color: #fffbeb; border: 1px solid #fde68a; border-left: 4px solid #d97706; padding: 18px 20px; border-radius: 6px; margin-bottom: 30px; }}
  .pdf-title {{ font-size: 14px; font-weight: 700; color: #92400e; margin: 0 0 4px 0; display: flex; align-items: center; }}
  .pdf-desc {{ font-size: 13px; color: #78350f; margin: 0; line-height: 1.5; }}

  .cta-wrapper {{ text-align: center; margin: 25px 0 10px 0; }}
  .btn-primary {{ display: inline-block; background-color: #005696; color: #ffffff !important; font-weight: 600; font-size: 14px; padding: 13px 30px; border-radius: 6px; text-decoration: none; letter-spacing: 0.5px; box-shadow: 0 4px 10px rgba(0, 86, 150, 0.2); transition: background-color 0.2s ease; }}

  .footer-bar {{ background-color: #0f172a; color: #94a3b8; padding: 28px 32px; text-align: center; font-size: 13px; border-top: 1px solid #1e293b; line-height: 1.6; }}
  .footer-links {{ margin-top: 12px; font-size: 12px; }}
  .footer-links a {{ color: #38bdf8; text-decoration: none; margin: 0 10px; font-weight: 600; }}
</style>
</head>
<body>
  <div class="email-container">
    <div class="header-bar">
      <h1 class="header-title">IEEE SB MBITS</h1>
      <div class="header-subtitle">Mar Baselios Institute of Technology & Science</div>
    </div>
    <div class="body-content">
      <div class="greeting">Dear {full_name},</div>
      
      <p class="intro-text">
        Thank you for contacting the <strong>IEEE MBITS Student Branch</strong>. Your support request has been registered under our executive committee ticketing system.
      </p>

      <div class="notice-banner">
        &bull; <strong>Action Required:</strong> Please refer to the attached official <strong>Support Document</strong> for complete membership guidance. Our team will contact you soon!
      </div>

      <table class="details-table">
        <thead>
          <tr>
            <th colspan="2">OFFICIAL FORM SUBMISSION LOG &bull; {timestamp_str}</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td class="label-col">Full Name</td>
            <td class="value-col"><strong>{full_name}</strong></td>
          </tr>
          <tr>
            <td class="label-col">Email Address</td>
            <td class="value-col"><a href="mailto:{user_email}" style="color: #005696; text-decoration: none; font-weight: 700;">{user_email}</a></td>
          </tr>
          <tr>
            <td class="label-col">Contact Phone</td>
            <td class="value-col"><a href="tel:{phone}" style="color: #005696; text-decoration: none; font-weight: 700;">{phone}</a></td>
          </tr>
          <tr>
            <td class="label-col">Department</td>
            <td class="value-col">{department}</td>
          </tr>
          <tr>
            <td class="label-col">Semester</td>
            <td class="value-col">{semester}</td>
          </tr>
        </tbody>
      </table>

      <div class="inquiry-card">
        <div class="inquiry-header">
          <span>EXECUTIVE INQUIRY SUMMARY</span>
          <span style="color: #005696; font-size: 10px; background: #e0f2fe; padding: 2px 8px; border-radius: 3px;">LOGGED</span>
        </div>
        <div class="inquiry-text">{user_message}</div>
      </div>

      <div class="pdf-card">
        <div class="pdf-title">📎 Attached Support Document</div>
        <div class="pdf-desc">We have attached the official <strong>IEEE SB MBITS Membership Support Guide (PDF)</strong> to this email for your detailed reference. Please review it — our team will reach out to you shortly.</div>
      </div>

      <div class="cta-wrapper">
        <a href="https://ieeembits.com" class="btn-primary">Visit Official IEEE MBITS Portal &rarr;</a>
      </div>
    </div>
    <div class="footer-bar">
      <p style="margin: 0 0 4px 0; font-weight: 700; color: #ffffff;">IEEE MBITS Student Branch</p>
      <p style="margin: 0; opacity: 0.85;">Mar Baselios Institute of Technology & Science &bull; Kothamangalam, Kerala - 686651</p>
      <div class="footer-links">
        <a href="https://ieeembits.com">IEEE MBITS Website</a> &bull;
        <a href="https://ieeekerala.org">IEEE Kerala Section</a> &bull;
        <a href="https://www.ieee.org">IEEE Global</a>
      </div>
    </div>
  </div>
</body>
</html>"""

CC_EMAIL = "ieeesbmbits@mbits.ac.in"

class IEEEServerHandler(http.server.SimpleHTTPRequestHandler):

    def do_POST(self):
        if self.path == '/api/send-email':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)

            try:
                data = json.loads(post_data.decode('utf-8'))
                full_name = data.get('fullName', 'N/A')
                phone = data.get('phone', 'N/A')
                user_email = data.get('email', 'N/A')
                department = data.get('department', 'N/A')
                semester = data.get('semester', 'N/A')
                user_message = data.get('message', 'No message query provided.')

                # 1. Admin Notification Email
                admin_msg = EmailMessage()
                admin_msg["Subject"] = f"IEEE Executive Notification: Support Request from {full_name} ({department})"
                admin_msg["From"] = SENDER_EMAIL
                admin_msg["To"] = SENDER_EMAIL
                admin_msg["Cc"] = CC_EMAIL
                
                plain_admin_text = f"New Support Request Submitted on IEEE MBITS Website\n\nName: {full_name}\nPhone: {phone}\nEmail: {user_email}\nDepartment: {department}\nSemester: {semester}\nQuery: {user_message}\n"
                admin_msg.set_content(plain_admin_text)

                admin_html = create_admin_html_email(full_name, phone, user_email, department, semester, user_message)
                admin_msg.add_alternative(admin_html, subtype='html')

                # 2. User Confirmation Email with PDF Attachment
                user_msg = EmailMessage()
                user_msg["Subject"] = "IEEE MBITS Student Branch - Support Request Confirmation & Membership Guide"
                user_msg["From"] = SENDER_EMAIL
                user_msg["To"] = user_email
                user_msg["Cc"] = CC_EMAIL
                
                plain_user_text = f"Dear {full_name},\n\nThank you for reaching out to IEEE MBITS Student Branch.\nWe received your query:\n\"{user_message}\"\n\nPlease refer to the attached official IEEE SB MBITS Support Guide (PDF). Our team will contact you soon!\n\nBest regards,\nIEEE MBITS Student Branch"
                user_msg.set_content(plain_user_text)

                user_html = create_user_html_email(full_name, phone, user_email, department, semester, user_message)
                user_msg.add_alternative(user_html, subtype='html')

                # Attach join.pdf if it exists
                if os.path.exists(PDF_FILE_NAME):
                    try:
                        with open(PDF_FILE_NAME, 'rb') as pdf_file:
                            pdf_data = pdf_file.read()
                            user_msg.add_attachment(
                                pdf_data,
                                maintype='application',
                                subtype='pdf',
                                filename='IEEE-SB-MBITS-Support-Guide.pdf'
                            )
                        print(f"[INFO] Attached {PDF_FILE_NAME} ({len(pdf_data)} bytes) to user email.")
                    except Exception as attach_err:
                        print(f"[WARNING] Could not attach PDF: {attach_err}")

                # Send via Gmail SMTP_SSL
                with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
                    smtp.login(SENDER_EMAIL, APP_PASSWORD)
                    smtp.send_message(admin_msg)
                    if user_email and '@' in user_email:
                        try:
                            smtp.send_message(user_msg)
                        except Exception as e:
                            print(f"Warning: Failed to send user confirmation email: {e}")

                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                response = {"success": True, "message": "Email sent successfully with PDF attachment!"}
                self.wfile.write(json.dumps(response).encode('utf-8'))
                print(f"[SUCCESS] Official Form Submission Log HTML email sent for {full_name} ({user_email})")

            except Exception as e:
                print(f"[ERROR] Failed to send email: {e}")
                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                response = {"success": False, "error": str(e)}
                self.wfile.write(json.dumps(response).encode('utf-8'))
        else:
            self.send_error(404, "Endpoint Not Found")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    with socketserver.TCPServer(("", PORT), IEEEServerHandler) as httpd:
        print(f"IEEE MBITS Server running at http://localhost:{PORT}")
        httpd.serve_forever()
