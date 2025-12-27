import smtplib
server=smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
username="jeevankarampudi27@gmail.com"
passw="hlqu jxyn bwew rbkb"
server.login(username,passw)
to=input("mailto:")
subject=input("enter subject of the mail")
body=input("enter body of the mail")
final=f"subject:{subject}\n\n {body}"
server.sendmail(username,to,final)
print(f"mail sent successfully to:{to}")
server.quit()