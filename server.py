import http.server
import socketserver
import json
import smtplib
from email.message import EmailMessage
import os

PORT = 8080
SENDER_EMAIL = "ieeesbmbits@gmail.com"
APP_PASSWORD = "hopfmpyjnuxmpcde"
PDF_FILE_NAME = "join.pdf"

def create_admin_html_email(full_name, phone, user_email, department, semester, user_message):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>New Support Request Notification</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f4f6f8; margin: 0; padding: 30px 15px; color: #2c3e50; line-height: 1.6; }}
  .email-container {{ max-width: 600px; margin: 0 auto; background: #ffffff; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08); border: 1px solid #e1e8ed; }}
  .header-bar {{ background-color: #003366; padding: 25px 30px; text-align: left; border-bottom: 4px solid #006699; }}
  .header-title {{ color: #ffffff; font-size: 20px; font-weight: 700; margin: 0; letter-spacing: 0.5px; text-transform: uppercase; }}
  .header-subtitle {{ color: #b0c4de; font-size: 12px; margin: 4px 0 0 0; text-transform: uppercase; letter-spacing: 1px; font-weight: 600; }}
  .body-content {{ padding: 35px 30px; background-color: #ffffff; }}
  .section-tag {{ display: inline-block; background-color: #e6f0fa; color: #004080; font-size: 11px; font-weight: 700; padding: 5px 12px; border-radius: 4px; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 20px; border: 1px solid #b8d5f2; }}
  
  .details-table {{ width: 100%; border-collapse: collapse; margin-bottom: 25px; border-radius: 6px; overflow: hidden; border: 1px solid #e1e8ed; }}
  .details-table td {{ padding: 12px 16px; border-bottom: 1px solid #e1e8ed; font-size: 14px; }}
  .details-table tr:last-child td {{ border-bottom: none; }}
  .label-col {{ font-weight: 600; color: #4a5568; background-color: #f8fafc; width: 35%; text-transform: uppercase; font-size: 12px; letter-spacing: 0.5px; }}
  .value-col {{ color: #1a202c; font-weight: 500; }}

  .message-card {{ background-color: #f8fafc; border-left: 4px solid #006699; padding: 20px; border-radius: 0 6px 6px 0; margin-top: 20px; border-top: 1px solid #e1e8ed; border-right: 1px solid #e1e8ed; border-bottom: 1px solid #e1e8ed; }}
  .message-title {{ font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; color: #004080; margin-bottom: 10px; }}
  .message-text {{ font-size: 14px; color: #2d3748; margin: 0; white-space: pre-wrap; font-style: normal; line-height: 1.6; }}

  .footer-bar {{ background-color: #002244; color: #a0aec0; padding: 20px 30px; text-align: center; font-size: 12px; border-top: 1px solid #00152b; }}
  .footer-text {{ margin: 0; color: #cbd5e0; font-weight: 500; }}
</style>
</head>
<body>
  <div class="email-container">
    <div class="header-bar">
      <h1 class="header-title">IEEE SB MBITS</h1>
      <div class="header-subtitle">New Support Request Notification</div>
    </div>
    <div class="body-content">
      <div class="section-tag">&bull; Website Form Submission</div>
      <table class="details-table">
        <tr>
          <td class="label-col">Full Name</td>
          <td class="value-col"><strong>{full_name}</strong></td>
        </tr>
        <tr>
          <td class="label-col">Email Address</td>
          <td class="value-col"><a href="mailto:{user_email}" style="color: #006699; text-decoration: none; font-weight: 600;">{user_email}</a></td>
        </tr>
        <tr>
          <td class="label-col">Phone Number</td>
          <td class="value-col"><a href="tel:{phone}" style="color: #006699; text-decoration: none; font-weight: 600;">{phone}</a></td>
        </tr>
        <tr>
          <td class="label-col">Department</td>
          <td class="value-col">{department}</td>
        </tr>
        <tr>
          <td class="label-col">Semester</td>
          <td class="value-col">{semester}</td>
        </tr>
      </table>

      <div class="message-card">
        <div class="message-title">Submitted Query / Message</div>
        <p class="message-text">{user_message}</p>
      </div>
    </div>
    <div class="footer-bar">
      <p class="footer-text">IEEE MBITS Student Branch &bull; Executive Committee Support Portal</p>
    </div>
  </div>
</body>
</html>"""

def create_user_html_email(full_name, phone, user_email, department, semester, user_message):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>IEEE SB MBITS - Support Confirmation</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f4f6f8; margin: 0; padding: 30px 15px; color: #2c3e50; line-height: 1.6; }}
  .email-container {{ max-width: 620px; margin: 0 auto; background: #ffffff; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08); border: 1px solid #e1e8ed; }}
  .header-bar {{ background-color: #003366; padding: 30px; text-align: left; border-bottom: 4px solid #006699; }}
  .header-title {{ color: #ffffff; font-size: 22px; font-weight: 700; margin: 0; letter-spacing: 0.5px; }}
  .header-subtitle {{ color: #b0c4de; font-size: 13px; margin: 4px 0 0 0; text-transform: uppercase; letter-spacing: 1.5px; font-weight: 600; }}
  .body-content {{ padding: 35px 30px; background-color: #ffffff; }}
  .greeting {{ font-size: 18px; font-weight: 700; color: #003366; margin-bottom: 16px; }}
  .intro-text {{ font-size: 15px; color: #4a5568; margin-bottom: 24px; line-height: 1.6; }}
  
  .details-box {{ background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 20px; margin-bottom: 25px; }}
  .details-header {{ font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; color: #004080; margin-bottom: 12px; border-bottom: 1px solid #cbd5e0; padding-bottom: 6px; }}
  .detail-row {{ font-size: 14px; color: #2d3748; margin-bottom: 8px; }}
  .detail-label {{ font-weight: 600; color: #718096; width: 110px; display: inline-block; }}
  .detail-val {{ font-weight: 600; color: #1a202c; }}

  .query-summary {{ background-color: #f0f7ff; border-left: 4px solid #006699; padding: 16px 20px; border-radius: 0 6px 6px 0; margin-bottom: 25px; }}
  .query-title {{ font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; color: #004080; margin-bottom: 6px; }}
  .query-text {{ font-size: 14px; color: #2d3748; margin: 0; font-style: italic; }}

  .pdf-attachment-box {{ background-color: #fff9e6; border: 1px solid #ffe58f; border-left: 4px solid #faad14; padding: 16px 20px; border-radius: 0 6px 6px 0; margin-bottom: 28px; }}
  .pdf-title {{ font-size: 14px; font-weight: 700; color: #873800; margin: 0 0 4px 0; }}
  .pdf-desc {{ font-size: 13px; color: #5c3c00; margin: 0; }}

  .cta-wrapper {{ text-align: center; margin: 30px 0 10px 0; }}
  .btn-primary {{ display: inline-block; background-color: #006699; color: #ffffff !important; font-weight: 600; font-size: 14px; padding: 12px 28px; border-radius: 5px; text-decoration: none; letter-spacing: 0.5px; transition: background-color 0.2s ease; }}

  .footer-bar {{ background-color: #002244; color: #cbd5e0; padding: 25px 30px; text-align: center; font-size: 13px; border-top: 1px solid #00152b; }}
  .footer-links {{ margin-top: 10px; font-size: 12px; }}
  .footer-links a {{ color: #63b3ed; text-decoration: none; margin: 0 8px; }}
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
        Thank you for contacting the <strong>IEEE MBITS Student Branch</strong>. We have successfully received your support request. <strong>Please refer to the attached Support Document for complete details — our team will contact you soon!</strong>
      </p>

      <div class="details-box">
        <div class="details-header">Your Submitted Academic Profile</div>
        <div class="detail-row">
          <span class="detail-label">Full Name:</span>
          <span class="detail-val">{full_name}</span>
        </div>
        <div class="detail-row">
          <span class="detail-label">Department:</span>
          <span class="detail-val">{department}</span>
        </div>
        <div class="detail-row">
          <span class="detail-label">Semester:</span>
          <span class="detail-val">{semester}</span>
        </div>
        <div class="detail-row">
          <span class="detail-label">Phone:</span>
          <span class="detail-val">{phone}</span>
        </div>
      </div>

      <div class="query-summary">
        <div class="query-title">Query Summary</div>
        <p class="query-text">"{user_message}"</p>
      </div>

      <div class="pdf-attachment-box">
        <div class="pdf-title">📎 Attached Support Document</div>
        <div class="pdf-desc">Please refer to the attached <strong>IEEE SB MBITS Support Document (PDF)</strong> for complete membership details. Our team will contact you soon!</div>
      </div>

      <div class="cta-wrapper">
        <a href="https://ieeembits.com" class="btn-primary">Visit Official IEEE MBITS Portal &rarr;</a>
      </div>
    </div>
    <div class="footer-bar">
      <p style="margin: 0; font-weight: 600; color: #ffffff;">IEEE MBITS Student Branch</p>
      <p style="margin: 4px 0 0 0;">Mar Baselios Institute of Technology & Science &bull; Kothamangalam, Kerala - 686651</p>
      <div class="footer-links">
        <a href="https://ieeembits.com">Website</a> &bull;
        <a href="https://ieeekerala.org">IEEE Kerala Section</a> &bull;
        <a href="https://www.ieee.org">IEEE.org</a>
      </div>
    </div>
  </div>
</body>
</html>"""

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
                admin_msg["Subject"] = f"IEEE Support Request: {full_name} ({department})"
                admin_msg["From"] = SENDER_EMAIL
                admin_msg["To"] = SENDER_EMAIL
                
                plain_admin_text = f"New Support Request Submitted on IEEE MBITS Website\n\nName: {full_name}\nPhone: {phone}\nEmail: {user_email}\nDepartment: {department}\nSemester: {semester}\nQuery: {user_message}\n"
                admin_msg.set_content(plain_admin_text)

                admin_html = create_admin_html_email(full_name, phone, user_email, department, semester, user_message)
                admin_msg.add_alternative(admin_html, subtype='html')

                # 2. User Confirmation Email with PDF Attachment
                user_msg = EmailMessage()
                user_msg["Subject"] = "Thank you for contacting IEEE MBITS Student Branch - Support Guide Attached"
                user_msg["From"] = SENDER_EMAIL
                user_msg["To"] = user_email
                
                plain_user_text = f"Dear {full_name},\n\nThank you for reaching out to IEEE MBITS Student Branch.\nWe received your query:\n\"{user_message}\"\n\nPlease find attached the official IEEE SB MBITS Membership Support Guide (PDF).\n\nBest regards,\nIEEE MBITS Student Branch"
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
                print(f"[SUCCESS] Professional executive HTML email with join.pdf attachment sent for {full_name} ({user_email})")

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
