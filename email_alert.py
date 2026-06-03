import smtplib

sender_email = "ashutoshmishra7275.mishra@gmail.com"
sender_password = "sfzk mzmo sxat rldl"

receiver_email = "ashutoshmishra7275.mishra@gmail.com"

message = """
Subject: CyberShield AI Alert

HIGH Threat User Detected!

Immediate Investigation Required.
"""

server = smtplib.SMTP("smtp.gmail.com", 587)

server.starttls()

server.login(
    sender_email,
    sender_password
)

server.sendmail(
    sender_email,
    receiver_email,
    message
)

server.quit()

print("Alert Sent Successfully") 