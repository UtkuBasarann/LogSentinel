import smtplib
from email.mime.text import MIMEText

def send_email_alert(ip_list, sender, password, recipient):
    body = "Şüpheli IP Listesi:\n" + "\n".join(ip_list)
    msg = MIMEText(body)
    msg["Subject"] = "LogSentinel Uyarısı: Şüpheli IP'ler"
    msg["From"] = sender
    msg["To"] = recipient

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender, password)
            server.send_message(msg)
        print("E-posta gönderildi.")
    except Exception as e:
        print(f"E-posta gönderilemedi: {e}")
