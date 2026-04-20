import datetime
import requests
import urllib.request
import xmltodict
import json

# check existed
check_earthquake_1 = None
check_earthquake_2 = None
check_temp_1 = None
check_temp_2 = None
check_rain = None
check_weather = None



def earthquake(c1, c2):
    global check_earthquake_1, check_earthquake_2

    # get earthquake and check existed
    # 第一有感 第二小區域
    url = ["https://opendata.cwa.gov.tw/api/v1/rest/datastore/E-A0015-001?Authorization=CWA-8994A3EB-109C-47CF-B746-0C21399158AE&limit=1", 
           "https://opendata.cwa.gov.tw/api/v1/rest/datastore/E-A0016-001?Authorization=CWA-8994A3EB-109C-47CF-B746-0C21399158AE&limit=1"
           ]
    for i in range(2):
        earthquake = requests.get(url[i]).json().get('records').get('Earthquake')[0]
        if i == 0 and earthquake == c1: continue
        elif i == 1 and earthquake == c2: return False
        else: break

    # get No.
    if earthquake.get('EarthquakeNo') % 1000 == 0:
        No = "無編號"
        check_earthquake_2 = earthquake
    else:
        No = earthquake.get('EarthquakeNo')
        check_earthquake_1 = earthquake

    # get value
    report = earthquake.get('ReportContent') # 地震報告
    time = earthquake.get('EarthquakeInfo').get('OriginTime') # 發生時間
    depth = earthquake.get('EarthquakeInfo').get('FocalDepth') # 深度
    location = earthquake.get('EarthquakeInfo').get('Epicenter').get('Location') # 位置
    location_Latitude = earthquake.get('EarthquakeInfo').get('Epicenter').get('EpicenterLatitude') # 北緯
    location_Longitude = earthquake.get('EarthquakeInfo').get('Epicenter').get('EpicenterLongitude') # 東經
    value = earthquake.get('EarthquakeInfo').get('EarthquakeMagnitude').get('MagnitudeValue') # 芮氏規模
    img_url = earthquake.get('ReportImageURI') # img url
    area_value = [[v.get('AreaDesc'), v.get('CountyName')] for v in reversed(earthquake.get('Intensity').get('ShakingArea')) if "最大震度" in v.get('AreaDesc')]

    # return
    return {
        "report": report,
        "No": No,
        "time": time,
        "depth": depth,
        "location": location,
        "location_Latitude": location_Latitude,
        "location_Longitude": location_Longitude,
        "value": value,
        "area_value": area_value,
        "img_url": img_url,
        "uptime": datetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")
    }


def temp(c1, c2):
    global check_temp_1, check_temp_2

    url = ["https://cwaopendata.s3.ap-northeast-1.amazonaws.com/Warning/W-C0033-004.cap", 
           "https://cwaopendata.s3.ap-northeast-1.amazonaws.com/Warning/W-C0033-005.cap"
           ]
    
    for i in range(2):
        urllib.request.urlretrieve(url[i], "./data/temp.cap")
        with open("./data/temp.cap", encoding='utf8') as xml_file:
            json_data = json.dumps(xmltodict.parse(xml_file.read()), ensure_ascii=False)
            with open("./data/temp.json", "w", encoding="utf8") as json_file:
                json_file.write(json_data)
            json_file.close()
        xml_file.close()
        if i == 0 and json_data == c1: continue
        elif i == 1 and json_data == c2: return False
        else:
            if i == 0: check_temp_1 = json_data
            else: check_temp_2 = json_data
            break

    with open("./data/temp.json", "r", encoding='utf8') as f:
        temp = json.load(f)
    f.close()

    event = temp.get('alert').get("info").get('event')
    time = temp.get('alert').get('sent').replace("T", " ").replace("+08:00", " ")
    description = temp.get('alert').get('info').get('description')
    instruction = temp.get('alert').get('info').get('instruction')
    try:
        area = [i.get('areaDesc') for i in temp.get('alert').get('info').get('area')]
    except:
        area = [temp.get('alert').get('info').get('area').get('areaDesc')]
    
    return {
        "event": event,
        "time": time,
        "description": description,
        "instruction": instruction,
        "area": area,
        "uptime": datetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")
    }

def rain(c):
    global check_rain
    url = "https://cwaopendata.s3.ap-northeast-1.amazonaws.com/Warning/W-C0033-003.cap"

    urllib.request.urlretrieve(url, "./data/rain.cap")
    with open("./data/rain.cap", encoding='utf8') as xml_file:
        json_data = json.dumps(xmltodict.parse(xml_file.read()), ensure_ascii=False)
        with open("./data/rain.json", "w", encoding="utf8") as json_file:
            json_file.write(json_data)
            json_file.close()
        json_file.close()
    xml_file.close()
    if json_data == c: return False

    check_rain = json_data
    with open("./data/rain.json", "r", encoding='utf8') as f:
        load = json.load(f)
    f.close()
    
    try:
        type = load.get('alert').get('info')[0].get('headline')
        time = load.get('alert').get('sent').replace("T", " ").replace("+08:00", " ")
        description = load.get('alert').get('info')[0].get('description')
        area = [i.get('areaDesc') for i in load.get('alert').get('info')[0].get('area')]
    except:
        type = load.get('alert').get('info').get('headline')
        time = load.get('alert').get('sent').replace("T", " ").replace("+08:00", " ")
        description = load.get('alert').get('info').get('description')
        area = [i.get('areaDesc') for i in load.get('alert').get('info').get('area')]
    
    
    return {
        "type": type,
        "time": time,
        "description": description,
        "area": area,
        "uptime": datetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")
    }
    

def weather(c):
    global check_weather
    url = "https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001?Authorization=CWA-8994A3EB-109C-47CF-B746-0C21399158AE"
    weather = requests.get(url).json()
    if weather == c: return False
    check_weather = weather
    
    location = []
    time = []
    wx = []
    min_temp = []
    max_temp = []
    descripiton = []


    for weather in weather.get('records').get('location'):
        location.append(weather.get('locationName'))
        time.append([f"{weather.get('weatherElement')[0].get('time')[i].get('startTime')} ~ {weather.get('weatherElement')[0].get('time')[i].get('endTime')}" for i in range(2)])
        wx.append([weather.get('weatherElement')[0].get('time')[i].get('parameter').get('parameterName') for i in range(2)])
        min_temp.append([weather.get('weatherElement')[2].get('time')[i].get('parameter').get('parameterName') for i in range(2)])
        max_temp.append([weather.get('weatherElement')[4].get('time')[i].get('parameter').get('parameterName') for i in range(2)])
        descripiton.append([weather.get('weatherElement')[3].get('time')[i].get('parameter').get('parameterName') for i in range(2)])
    
    
    return {
        "location": location,
        "time": time,
        "wx": wx,
        "min_temp": min_temp,
        "max_temp": max_temp,
        "descripiton": descripiton,
        "uptime": datetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")
    }