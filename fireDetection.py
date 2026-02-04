import cv2
import smtplib
import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from playsound import playsound


fire_cascade = cv2.CascadeClassifier('fire_detection.xml')

cap = cv2.VideoCapture(0)

while(True):
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    fire = fire_cascade.detectMultiScale(frame, 1.2, 5)

    for (x,y,w,h) in fire:
        cv2.rectangle(frame,(x-20,y-20),(x+w+20,y+h+20),(255,0,0),2)
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]
        print("fire is detected")
        playsound("audio.mp3")
        current_datetime = datetime.datetime.now()
        formatted_datetime = current_datetime.strftime("%Y-%m-%d %H:%M:%S")
        sender_email = "santhoshmanibabu2006@gmail.com"
        receiver_email = "Karthikavembumari@gmail.com"
        password = "pwcm ssij thzd ivxr"

# Create message container - the correct MIME type is multipart/alternative.
        msg = MIMEMultipart('alternative')
        msg['From'] = sender_email
        msg['To'] = receiver_email
        msg['Subject'] = "Fire Alert at : "+ formatted_datetime

# Create the body of the message (a plain-text and an HTML version).
        text = "Take necessary steps"
        html = """\
        <html>
        <body>
        <p>Fire Occured <strong>Take Immediate Steps</strong></p>
        </body>
        </html>
        """

# Attach both plain and HTML versions of the email.
        part1 = MIMEText(text, 'plain')
        part2 = MIMEText(html, 'html')
        msg.attach(part1)
        msg.attach(part2)

# Create SMTP session
        # server = smtplib.SMTP('smtp.gmail.com', 587)  
        server = smtplib.SMTP('74.125.140.108', 587)  # direct Gmail SMTP IP

        server.starttls()
        server.login(sender_email, password)

# Send the message via the server.
        server.sendmail(sender_email, receiver_email, msg.as_string())

# Terminate the SMTP session and close the connection
        server.quit()
        print("Alert Mail Sent")

    cv2.imshow('frame', frame)
    if cv2.waitKey(1) & 0xFF == ord('m'):
        break
cap.release()
cv2.destroyAllWindows()