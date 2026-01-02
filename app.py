#step1 import requiremnet module
#smtplib is used to send emails using smtp protocol
import smtplib
import os
from dotenv import load_dotenv
#step2
#read the  .env file and loads variable into sysm
load_dotenv()

#step3 fetch email configuration
#smtp server address(ex-smtp.gmail.com)
EMAIL_HOST= os.getenv("EMAIL_HOST")

#smtp port nym(587 is used for TLS encrption
EMAIL_PORT =int(os.getenv("EMAIL_PORT"))

#sender email address
EMAIL_USER =os.getenv("EMAIL_USER")

#sender email pswd
EMAIL_PASSWORD =os.getenv("EMAIL_PASSWORD")

#step 4
#email will be sent to each addess
recipients =[
    "badugumerina@gmail.com",
    "sruthi072005@gmail.com",
    "nareusharani@gmail.com",
    "vishnupriyavishnupriya8554@gmail.com"
]

#step5  define email msg

message ="""Subject: Python Training Notification

Hello,

This is Your shirisha,

I hope u fine all of You,

Please do not reply to this email,

Mirandaru naku konichi ivvandi

ittlu mi siri


Regards,
shirisha
sireeshareddy2265@gmail.com
"""

#step6 create smtp connection
#connect to smtp server using host and port
server =smtplib.SMTP(EMAIL_HOST,EMAIL_PORT)

#enable TLS Encrption for secure communication
server.starttls()


#step7 login to the email server
#authenticate using sender email and password from .env
server.login(EMAIL_USER,EMAIL_PASSWORD)

#step8 :send email to multiple recipents
#loop through each recipent email address
for receiver in recipients:
    #send email
    server.sendmail(
        EMAIL_USER, #sender email
        receiver,  #receiver email
        message   #email content
    )

    #print confirmmation after sending each email
    print(f"Email sent successfully to {receiver}")

#step9 :close smtp connection
#always close the connection after sending the emails
server.quit()