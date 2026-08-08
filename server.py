import http.server
import socketserver
import json
import smtplib
from email.message import EmailMessage
import os

PORT = 8080
SENDER_EMAIL = "ieeesbmbits@gmail.com"
APP_PASSWORD = "hopfmpyjnuxmpcde"

def create_admin_html_email(full_name, user_email, user_message):
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {{ font-family: 'Space Grotesk', Helvetica, Arial, sans-serif; background-color: #f4f4f5; margin: 0; padding: 25px 15px; color: #000000; }}
  .email-card {{ max-width: 580px; margin: 0 auto; background: #ffffff; border: 4px solid #000000; box-shadow: 8px 8px 0px #000000; border-radius: 4px; overflow: hidden; }}
  .header {{ background: #ffde59; padding: 25px 20px; border-bottom: 4px solid #000000; text-align: center; }}
  .header h1 {{ font-family: 'Orbitron', Arial, sans-serif; font-size: 22px; font-weight: 800; margin: 0; text-transform: uppercase; color: #000000; letter-spacing: 1px; }}
  .header p {{ margin: 6px 0 0 0; font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 1.5px; color: #000000; }}
  .content {{ padding: 25px 20px; background: #ffffff; }}
  .badge {{ display: inline-block; background: #000000; color: #ffde59; font-weight: 700; font-size: 11px; padding: 6px 12px; text-transform: uppercase; margin-bottom: 20px; border: 2px solid #000000; font-family: sans-serif; }}
  .info-table {{ width: 100%; border-collapse: collapse; margin-bottom: 20px; border: 3px solid #000000; }}
  .info-table td {{ padding: 12px; border: 2px solid #000000; font-size: 14px; font-family: sans-serif; }}
  .info-table td.label {{ font-weight: 700; background: #ffde59; width: 32%; text-transform: uppercase; font-size: 12px; }}
  .query-box {{ background: #fffde6; border: 3px solid #000000; box-shadow: 4px 4px 0px #000000; padding: 16px; margin-top: 15px; border-radius: 2px; }}
  .query-box h4 {{ margin: 0 0 10px 0; text-transform: uppercase; font-size: 12px; letter-spacing: 1px; color: #000000; font-family: sans-serif; }}
  .query-box p {{ margin: 0; font-size: 14px; line-height: 1.6; color: #111111; white-space: pre-wrap; font-family: sans-serif; }}
  .footer {{ background: #000000; color: #ffffff; padding: 18px 20px; text-align: center; border-top: 4px solid #000000; font-size: 12px; font-weight: 600; font-family: sans-serif; }}
</style>
</head>
<body>
  <div class="email-card">
    <div class="header">
      <h1>IEEE MBITS WEBSITE</h1>
      <p>New Support Request</p>
    </div>
    <div class="content">
      <div class="badge">SUBMISSION RECEIVED</div>
      <table class="info-table">
        <tr>
          <td class="label">Full Name</td>
          <td><strong>{full_name}</strong></td>
        </tr>
        <tr>
          <td class="label">Email Address</td>
          <td><a href="mailto:{user_email}" style="color: #000000; font-weight: 700; text-decoration: underline;">{user_email}</a></td>
        </tr>
      </table>
      <div class="query-box">
        <h4>SUPPORT QUERY MESSAGE:</h4>
        <p>{user_message}</p>
      </div>
    </div>
    <div class="footer">
      IEEE MBITS Student Branch &bull; Automatic Form Notification
    </div>
  </div>
</body>
</html>"""

def create_user_html_email(full_name, user_email, user_message):
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {{ font-family: 'Space Grotesk', Helvetica, Arial, sans-serif; background-color: #f4f4f5; margin: 0; padding: 25px 15px; color: #000000; }}
  .email-card {{ max-width: 580px; margin: 0 auto; background: #ffffff; border: 4px solid #000000; box-shadow: 8px 8px 0px #000000; border-radius: 4px; overflow: hidden; }}
  .header {{ background: #ffde59; padding: 25px 20px; border-bottom: 4px solid #000000; text-align: center; }}
  .header h1 {{ font-family: 'Orbitron', Arial, sans-serif; font-size: 22px; font-weight: 800; margin: 0; text-transform: uppercase; color: #000000; letter-spacing: 1px; }}
  .header p {{ margin: 6px 0 0 0; font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 1.5px; color: #000000; }}
  .content {{ padding: 30px 22px; background: #ffffff; }}
  .badge {{ display: inline-block; background: #000000; color: #ffde59; font-weight: 700; font-size: 11px; padding: 6px 12px; text-transform: uppercase; margin-bottom: 20px; border: 2px solid #000000; font-family: sans-serif; }}
  .greeting {{ font-size: 18px; font-weight: 700; margin-bottom: 15px; color: #000000; font-family: sans-serif; }}
  .message-text {{ font-size: 15px; line-height: 1.6; color: #222222; margin-bottom: 20px; font-family: sans-serif; }}
  .query-box {{ background: #fafafa; border: 3px solid #000000; box-shadow: 4px 4px 0px #000000; padding: 16px; margin: 20px 0; border-radius: 2px; }}
  .query-box h4 {{ margin: 0 0 8px 0; font-size: 12px; text-transform: uppercase; letter-spacing: 1px; color: #000000; font-family: sans-serif; }}
  .query-box p {{ margin: 0; font-size: 14px; line-height: 1.5; color: #444444; font-style: italic; font-family: sans-serif; }}
  .cta-btn {{ display: inline-block; background: #ffde59; color: #000000; font-weight: 800; font-size: 13px; text-transform: uppercase; padding: 12px 20px; border: 3px solid #000000; box-shadow: 4px 4px 0px #000000; text-decoration: none; margin-top: 15px; font-family: sans-serif; }}
  .footer {{ background: #000000; color: #ffffff; padding: 20px; text-align: center; border-top: 4px solid #000000; font-size: 12px; font-family: sans-serif; }}
  .footer a {{ color: #ffde59; text-decoration: underline; font-weight: 700; }}
</style>
</head>
<body>
  <div class="email-card">
    <div class="header">
      <h1>IEEE SB MBITS</h1>
      <p>Advancing Technology for Humanity</p>
    </div>
    <div class="content">
      <div class="badge">STATUS: REQUEST RECEIVED</div>
      <div class="greeting">Hello {full_name},</div>
      <p class="message-text">
        Thank you for reaching out to <strong>IEEE MBITS Student Branch</strong>! We have received your query and our executive committee team will respond to you at <strong>{user_email}</strong> as soon as possible.
      </p>
      <div class="query-box">
        <h4>YOUR SUBMITTED QUERY:</h4>
        <p>"{user_message}"</p>
      </div>
      <p style="font-size: 14px; line-height: 1.5; margin-top: 20px; font-family: sans-serif;">
        Discover more about our technical chapters, workshops, and benefits by visiting our portal:
      </p>
      <a href="https://ieeembits.com" class="cta-btn">Visit IEEE MBITS Website &rarr;</a>
    </div>
    <div class="footer">
      <p style="margin: 0 0 6px 0; font-weight: 700; font-size: 13px;">IEEE MBITS Student Branch</p>
      <p style="margin: 0; opacity: 0.85;">Mar Baselios Institute of Technology & Science &bull; Kothamangalam</p>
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
                user_email = data.get('email', 'N/A')
                user_message = data.get('message', 'No message query provided.')

                # 1. Admin Email (Plain Text + HTML Template matching website UI)
                admin_msg = EmailMessage()
                admin_msg["Subject"] = f"New Support Request from {full_name}"
                admin_msg["From"] = SENDER_EMAIL
                admin_msg["To"] = SENDER_EMAIL
                
                plain_admin_text = f"New Support Request Submitted on IEEE MBITS Website\n\nName: {full_name}\nEmail: {user_email}\nQuery: {user_message}\n"
                admin_msg.set_content(plain_admin_text)

                admin_html = create_admin_html_email(full_name, user_email, user_message)
                admin_msg.add_alternative(admin_html, subtype='html')

                # 2. User Email (Plain Text + HTML Template matching website UI)
                user_msg = EmailMessage()
                user_msg["Subject"] = "Thank you for contacting IEEE MBITS Student Branch!"
                user_msg["From"] = SENDER_EMAIL
                user_msg["To"] = user_email
                
                plain_user_text = f"Hello {full_name},\n\nThank you for reaching out to IEEE MBITS Student Branch!\nWe received your query:\n\"{user_message}\"\n\nOur team will get back to you shortly.\n\nBest regards,\nIEEE MBITS Student Branch"
                user_msg.set_content(plain_user_text)

                user_html = create_user_html_email(full_name, user_email, user_message)
                user_msg.add_alternative(user_html, subtype='html')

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
                response = {"success": True, "message": "Email sent successfully!"}
                self.wfile.write(json.dumps(response).encode('utf-8'))
                print(f"[SUCCESS] Website-styled HTML email sent for {full_name} ({user_email})")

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
