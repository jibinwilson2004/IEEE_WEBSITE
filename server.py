import http.server
import socketserver
import json
import smtplib
from email.message import EmailMessage
import os

PORT = 8080
SENDER_EMAIL = "ieeesbmbits@gmail.com"
APP_PASSWORD = "hopfmpyjnuxmpcde"

def create_admin_html_email(full_name, phone, user_email, department, semester, user_message):
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f0f0f2; margin: 0; padding: 25px 15px; color: #000000; }}
  .email-card {{ max-width: 600px; margin: 0 auto; background: #ffffff; border: 4px solid #000000; box-shadow: 8px 8px 0px #000000; border-radius: 6px; overflow: hidden; }}
  .header {{ background: #ffde59; padding: 25px 20px; border-bottom: 4px solid #000000; text-align: center; }}
  .header h1 {{ font-family: 'Impact', 'Arial Black', sans-serif; font-size: 26px; margin: 0; text-transform: uppercase; color: #000000; letter-spacing: 1.5px; }}
  .header p {{ margin: 6px 0 0 0; font-size: 13px; font-weight: 800; text-transform: uppercase; letter-spacing: 2px; color: #000000; }}
  .content {{ padding: 28px 24px; background: #ffffff; }}
  .badge {{ display: inline-block; background: #000000; color: #a6ff00; font-weight: 800; font-size: 12px; padding: 7px 14px; text-transform: uppercase; margin-bottom: 22px; border: 3px solid #000000; box-shadow: 3px 3px 0px #000000; letter-spacing: 1px; }}
  
  .grid-container {{ display: table; width: 100%; margin-bottom: 20px; }}
  .grid-row {{ display: table-row; }}
  .grid-cell {{ display: table-cell; padding: 10px; vertical-align: top; }}
  
  .card-item {{ border: 3px solid #000000; box-shadow: 4px 4px 0px #000000; padding: 12px 14px; margin-bottom: 14px; border-radius: 4px; }}
  .card-yellow {{ background: #ffde59; }}
  .card-cyan {{ background: #00f0ff; }}
  .card-pink {{ background: #ff66c4; }}
  .card-lime {{ background: #a6ff00; }}
  .card-lavender {{ background: #e6d5ff; }}
  
  .card-label {{ font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 1px; color: #000000; margin-bottom: 4px; }}
  .card-val {{ font-size: 15px; font-weight: 700; color: #000000; word-break: break-word; }}

  .query-box {{ background: #fffde6; border: 4px solid #000000; box-shadow: 6px 6px 0px #000000; padding: 20px; margin-top: 20px; border-radius: 4px; }}
  .query-title {{ font-size: 13px; font-weight: 800; text-transform: uppercase; letter-spacing: 1px; color: #000000; margin-bottom: 10px; display: inline-block; background: #ff66c4; color: #000000; padding: 4px 10px; border: 2px solid #000; }}
  .query-text {{ font-size: 15px; line-height: 1.6; color: #111111; margin: 0; white-space: pre-wrap; font-weight: 500; }}

  .footer {{ background: #000000; color: #ffffff; padding: 18px 20px; text-align: center; border-top: 4px solid #000000; font-size: 13px; font-weight: 700; letter-spacing: 0.5px; }}
</style>
</head>
<body>
  <div class="email-card">
    <div class="header">
      <h1>IEEE SB MBITS</h1>
      <p>NEW SUPPORT REQUEST SUBMISSION</p>
    </div>
    <div class="content">
      <div class="badge">&starf; NEW STUDENT QUERY RECEIVED</div>

      <div class="card-item card-yellow">
        <div class="card-label">Full Name</div>
        <div class="card-val">{full_name}</div>
      </div>

      <div class="card-item card-cyan">
        <div class="card-label">Email Address</div>
        <div class="card-val"><a href="mailto:{user_email}" style="color: #000000; text-decoration: underline;">{user_email}</a></div>
      </div>

      <div class="card-item card-pink">
        <div class="card-label">Phone / WhatsApp</div>
        <div class="card-val"><a href="tel:{phone}" style="color: #000000; text-decoration: underline;">{phone}</a></div>
      </div>

      <div class="card-item card-lime">
        <div class="card-label">Department</div>
        <div class="card-val">{department}</div>
      </div>

      <div class="card-item card-lavender">
        <div class="card-label">Semester</div>
        <div class="card-val">{semester}</div>
      </div>

      <div class="query-box">
        <div class="query-title">Student Query Message:</div>
        <p class="query-text">{user_message}</p>
      </div>
    </div>
    <div class="footer">
      IEEE MBITS Student Branch &bull; Executive Committee Support Portal
    </div>
  </div>
</body>
</html>"""

def create_user_html_email(full_name, phone, user_email, department, semester, user_message):
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f0f0f2; margin: 0; padding: 25px 15px; color: #000000; }}
  .email-card {{ max-width: 600px; margin: 0 auto; background: #ffffff; border: 4px solid #000000; box-shadow: 8px 8px 0px #000000; border-radius: 6px; overflow: hidden; }}
  .header {{ background: #ffde59; padding: 28px 20px; border-bottom: 4px solid #000000; text-align: center; }}
  .header h1 {{ font-family: 'Impact', 'Arial Black', sans-serif; font-size: 28px; margin: 0; text-transform: uppercase; color: #000000; letter-spacing: 1.5px; }}
  .header p {{ margin: 6px 0 0 0; font-size: 13px; font-weight: 800; text-transform: uppercase; letter-spacing: 2px; color: #000000; }}
  .content {{ padding: 30px 24px; background: #ffffff; }}
  .status-badge {{ display: inline-block; background: #a6ff00; color: #000000; font-weight: 800; font-size: 12px; padding: 8px 16px; text-transform: uppercase; margin-bottom: 22px; border: 3px solid #000000; box-shadow: 4px 4px 0px #000000; letter-spacing: 1px; }}
  .greeting {{ font-size: 20px; font-weight: 800; margin-bottom: 15px; color: #000000; }}
  .message-text {{ font-size: 15px; line-height: 1.6; color: #222222; margin-bottom: 20px; font-weight: 500; }}
  
  .details-container {{ background: #e6d5ff; border: 3px solid #000000; box-shadow: 5px 5px 0px #000000; padding: 18px; margin: 20px 0; border-radius: 4px; }}
  .details-title {{ font-size: 12px; font-weight: 800; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 10px; color: #000000; }}
  .tag {{ display: inline-block; background: #ffde59; color: #000000; border: 2px solid #000000; font-weight: 700; font-size: 12px; padding: 4px 10px; margin-right: 6px; margin-bottom: 6px; border-radius: 3px; }}
  .tag-cyan {{ background: #00f0ff; }}
  .tag-pink {{ background: #ff66c4; }}

  .query-box {{ background: #fffde6; border: 3px solid #000000; box-shadow: 4px 4px 0px #000000; padding: 16px; margin-top: 15px; border-radius: 3px; }}
  .query-box h4 {{ margin: 0 0 8px 0; font-size: 12px; text-transform: uppercase; letter-spacing: 1px; color: #000000; }}
  .query-box p {{ margin: 0; font-size: 14px; line-height: 1.5; color: #333333; font-style: italic; }}

  .cta-btn {{ display: inline-block; background: #ffde59; color: #000000; font-weight: 800; font-size: 14px; text-transform: uppercase; padding: 14px 24px; border: 4px solid #000000; box-shadow: 5px 5px 0px #000000; text-decoration: none; margin-top: 22px; border-radius: 4px; letter-spacing: 0.5px; transition: all 0.2s; }}
  
  .footer {{ background: #000000; color: #ffffff; padding: 22px 20px; text-align: center; border-top: 4px solid #000000; font-size: 13px; }}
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
      <div class="status-badge">&check; SUPPORT REQUEST CONFIRMED</div>
      <div class="greeting">Hello {full_name}! 👋</div>
      <p class="message-text">
        Thank you for contacting <strong>IEEE MBITS Student Branch</strong>! We have received your query and our team will get back to you shortly at <strong>{user_email}</strong> / <strong>{phone}</strong>.
      </p>

      <div class="details-container">
        <div class="details-title">YOUR SUBMITTED PROFILE DETAILS:</div>
        <span class="tag">{department}</span>
        <span class="tag tag-cyan">{semester}</span>
        <span class="tag tag-pink">Phone: {phone}</span>
      </div>

      <div class="query-box">
        <h4>YOUR QUERY MESSAGE:</h4>
        <p>"{user_message}"</p>
      </div>

      <p style="font-size: 14px; line-height: 1.5; margin-top: 22px; font-weight: 600;">
        Explore our technical societies, events, hackathons, and membership benefits:
      </p>
      <a href="https://ieeembits.com" class="cta-btn">Visit IEEE MBITS Portal &rarr;</a>
    </div>
    <div class="footer">
      <p style="margin: 0 0 6px 0; font-weight: 800; font-size: 14px; color: #ffde59;">IEEE MBITS Student Branch</p>
      <p style="margin: 0; opacity: 0.9;">Mar Baselios Institute of Technology & Science &bull; Kothamangalam</p>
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

                # 1. Admin Email (Plain Text + Colorful Website HTML Template)
                admin_msg = EmailMessage()
                admin_msg["Subject"] = f"New Support Request: {full_name} ({department})"
                admin_msg["From"] = SENDER_EMAIL
                admin_msg["To"] = SENDER_EMAIL
                
                plain_admin_text = f"New Support Request Submitted on IEEE MBITS Website\n\nName: {full_name}\nPhone: {phone}\nEmail: {user_email}\nDepartment: {department}\nSemester: {semester}\nQuery: {user_message}\n"
                admin_msg.set_content(plain_admin_text)

                admin_html = create_admin_html_email(full_name, phone, user_email, department, semester, user_message)
                admin_msg.add_alternative(admin_html, subtype='html')

                # 2. User Email (Plain Text + Colorful Website HTML Template)
                user_msg = EmailMessage()
                user_msg["Subject"] = "Thank you for contacting IEEE MBITS Student Branch!"
                user_msg["From"] = SENDER_EMAIL
                user_msg["To"] = user_email
                
                plain_user_text = f"Hello {full_name},\n\nThank you for reaching out to IEEE MBITS Student Branch!\nWe received your query:\n\"{user_message}\"\n\nOur team will get back to you shortly.\n\nBest regards,\nIEEE MBITS Student Branch"
                user_msg.set_content(plain_user_text)

                user_html = create_user_html_email(full_name, phone, user_email, department, semester, user_message)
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
                print(f"[SUCCESS] Vibrant Neo-Brutalist HTML email sent for {full_name} ({department}, {semester})")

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
