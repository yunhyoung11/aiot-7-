import urllib.request           # 웹 요청 라이브러리 가져오기 
import json                     # json 데이터 가져오기 
import datetime                 # 날짜, 시간 데이터 가져오기 
import asyncio                  # 비동기 실행 라이브러리 가져오기 
from telegram import Bot        #텔레그램 봇 객체 

telegram_id = '730238165'   #본인의 텔레그램 아이디 
my_token = '5400967414:AAEmAvwaQF6du8gny7A9upRniGvtHOi-Ro0'    #본인의 텔레그램 토큰 
api_key = '8615131870:AAG68O3Rqo9YRfzdAVLrsp0US1UObcXa1bo'       #본인의 API 키 

bot = Bot(token=my_token)   # 토큰으로 봇 객체 생

ALERT_HOURS = [7, 10, 13, 16, 19, 22]       #알림 시간 설정                               # Hourly alerts every 3 hours
ALERT_TIMES = ["08:30", "15:20"]            #특정 시간 알림                               # Custom time alerts (add your times here)

def getWeather():   #날씨를 가져오는 함수 
    url = f"https://api.openweathermap.org/data/2.5/forecast?q=Seoul&appid={api_key}&units=metric&lang=en&cnt=8"  #서울 날씨 API요청 

    with urllib.request.urlopen(url) as r:    #URL을 열어서 데이터를 가져옴 
        data = json.loads(r.read())           #받은 JSON 데이터를 파이썬 데이터로 변환 

    text = ""    #결과 문자열을 저장할 변수 
    for i in range(8):  #날씨 8개 반복 
        item = data['list'][i]    #i번째 날씨 데이터 
        hour = str((int(item['dt_txt'][11:13]) + 9) % 24).zfill(2) #UTC시간을 한국시간으로 변환 
        temp = item['main']['temp']  #온도 가져옴 
        humi = item['main']['humidity']#습도 가져옴 
        desc = item['weather'][0]['description']   #날씨 상태 가져옴 
        text += f"({hour}h {temp}C {humi}% {desc})\n"     #한 줄로 문자열에 추가 

    return text   #문자열 반환 

async def main():     #비동기 메인 함수 시작 
    try:            #에러 처리  
        while True:   #무한 반복 
            now = datetime.datetime.now()  #현재 시간 가져오기 
            hm = now.strftime('%H:%M')     #시:분 형식으로 변환                                 # Current time as HH:MM (e.g. "08:30")

            is_alert_hour = now.hour in ALERT_HOURS and now.minute == 0 and now.second == 0   # Check scheduled hour alert    #정각 알림 조건 체크 
            is_alert_time = hm in ALERT_TIMES and now.second == 0                             # Check custom time alert     

            if is_alert_hour or is_alert_time:  #하나라도 맞으면 실행 
                msg = getWeather()  #날씨 데이터 가져옴 
                print(msg)          #출력 
                await bot.send_message(chat_id=telegram_id, text=msg)  #텔레그램으로 메세지 전송 

            await asyncio.sleep(1)      #1초 대기 

    except KeyboardInterrupt:       #컨트롤 c로 종료 
        pass      #아무것도 하지 않고 종료 

asyncio.run(main())     #비동기 프로그램 실행  
