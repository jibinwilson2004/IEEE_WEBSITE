import http.server
import socketserver
import json
import smtplib
from email.message import EmailMessage
import os

PORT = 8080
SENDER_EMAIL = "ieeesbmbits@gmail.com"
APP_PASSWORD = "hopfmpyjnuxmpcde"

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
                user_message = data.get('message', 'No query text provided.')

                # 1. Email to IEEE SB MBITS Admin
                admin_msg = EmailMessage()
                admin_msg["Subject"] = f"New Support Request from {full_name}"
                admin_msg["From"] = SENDER_EMAIL
                admin_msg["To"] = SENDER_EMAIL
                
                admin_body = f"""New Support Request Submitted on IEEE MBITS Website

Full Name: {full_name}
Phone Number: {phone}
Email Address: {user_email}

Query Message:
{user_message}

---
Sent automatically via IEEE MBITS Website Server.
"""
                admin_msg.set_content(admin_body)

                # 2. Confirmation Email to User
                user_msg = EmailMessage()
                user_msg["Subject"] = "Thank you for contacting IEEE MBITS Student Branch!"
                user_msg["From"] = SENDER_EMAIL
                user_msg["To"] = user_email
                
                user_body = f"""Dear {full_name},

Thank you for reaching out to IEEE MBITS Student Branch!

We have received your support request regarding:
"{user_message}"

Our team will review your query and get back to you shortly at {phone} / {user_email}.

Best regards,
IEEE MBITS Student Branch
Mar Baselios Institute of Technology & Science
Website: https://ieeembits.com
"""
                user_msg.set_content(user_body)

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
                print(f"[SUCCESS] Email sent for {full_name} ({user_email})")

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
