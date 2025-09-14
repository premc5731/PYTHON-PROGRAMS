import smtplib
# creates SMTP session
s = smtplib.SMTP('smtp.gmail.com', 587)
# start TLS for security
s.starttls()
# Authentication
s.login("ajay194703@gmail.com", "lcomjjnktdfuyiqi")
# message to be sent
message = "Hi this is from pc"
# sending the mail
s.sendmail("ajay194703@gmail.com", "premc5731@gmail.com", message)
# terminating the session
s.quit()
print("Email sent")