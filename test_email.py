import smtplib

sender = "yg311347@gmail.com"
password = "zqoopejsmkzvrqag"
receiver = "yeddulaganesh47@gmail.com"

server = smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(sender,password)

message = "Subject: Test Email\n\nHello from Python"

server.sendmail(sender,receiver,message)

server.quit()

print("Email Sent")