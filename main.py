import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
my_lat=28.6667
my_lng=77.4333
parameters={
    'lat':my_lat,
    'lon':my_lng,
    'appid':'50c7e0f89eefa360e748f7bffa23c600',
    'cnt':4
}
response = requests.get("https://api.openweathermap.org/data/2.5/forecast",params=parameters)
response.raise_for_status()
weather_data=response.json()
print(weather_data)
weather_id=[]
will_rain=False
for i in range(0,4):
   weather_id.append(weather_data['list'][i]['weather'][0]['id'])
print(weather_id)

for i in weather_id:
    if int(i) <700:
        will_rain=True

if will_rain:
    print('Please bring your Umbrella')
    with smtplib.SMTP('smtp.gmail.com',587) as connection:
        connection.starttls()
        connection.login("sanskritisharma751@gmail.com", "yymf xtuq rrkr emmq")
        msg=MIMEMultipart()
        msg['From'] = "sanskritisharma751@gmail.com"
        msg['To'] = "sanskritisharma751@gmail.com"
        msg['Subject'] = "Hey Sanskriti!"
        body='Its going to be rain today:).Please bring your Umbrella🍃🌧☔💦'
        msg.attach(MIMEText(body, 'plain','utf-8'))
        connection.sendmail(
            from_addr="<sanskritisharma751@gmail.com>",
            to_addrs="<sanskritisharma751@gmail.com>",
            msg=msg.as_string()
        )