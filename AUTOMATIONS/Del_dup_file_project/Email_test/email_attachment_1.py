
# libraries to be imported
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

print("Sending email...")
 
from_address = "ajay194703@gmail.com"
to_address = "premc14731@gmail.com"
password = "lcomjjnktdfuyiqi"
 
# instance of MIMEMultipart
msg = MIMEMultipart()

msg['From'] = from_address
msg['To'] = to_address
msg['Subject'] = "Delete Duplicate Files Log-file"

body = "These are the log files of python script scheduled to delete duplicate files"

# attach the body with the msg instance
msg.attach(MIMEText(body, 'plain'))

# open the file to be sent 
filename = "Automation_1 copy 2.py"
attachment = open(r"C:\Users\premc\Desktop\MARVELLOUS_GIT_CLONE\CLASS_ROOM_PROGRAMS\PY_ML_GENAI_MI\AUTOMATIONS\Del_dup_file_project\Marvellous\Automation_1 copy 2.py", "rb")

# instance of MIMEBase and named as p
p = MIMEBase('application', 'octet-stream')

# To change the payload into encoded form
p.set_payload((attachment).read())

encoders.encode_base64(p)
 
p.add_header('Content-Disposition', "attachment; filename= %s" % filename)

msg.attach(p)

server_connection = smtplib.SMTP('smtp.gmail.com', 587)
server_connection.starttls()
server_connection.login(from_address, password)
text = msg.as_string()
server_connection.sendmail(from_address, to_address, text)
server_connection.quit()

print("Email sent sucessfull")