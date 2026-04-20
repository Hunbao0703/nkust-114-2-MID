import datetime
import opendata

from flask import Flask, render_template, jsonify

app = Flask(__name__)


# tmp
earthquake_tmp = None
temp_tmp = None
rain_tmp = None
weather_tmp = None

# api
@app.route("/api/earthquake")
def api_earthqauke():
    global earthquake_tmp
    earthquake = opendata.earthquake(opendata.check_earthquake_1, opendata.check_earthquake_2)
    if earthquake: 
        earthquake_tmp = earthquake
        return earthquake
    else: 
        earthquake_tmp['uptime'] = datetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")
        return earthquake_tmp
    
@app.route("/api/temp")
def api_temp():
    global temp_tmp
    temp = opendata.temp(opendata.check_temp_1, opendata.check_temp_2)
    if temp: 
        temp_tmp = temp
        return temp
    else: 
        temp_tmp['uptime'] = datetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")
        return temp_tmp
    
@app.route("/api/rain")
def api_rain():
    global rain_tmp
    rain = opendata.rain(opendata.check_rain)
    if rain: 
        rain_tmp = rain
        return rain
    else: 
        rain_tmp['uptime'] = datetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")
        return rain_tmp
    
@app.route("/api/weather")
def api_weather():
    global weather_tmp
    weather = opendata.weather(opendata.check_weather)
    if weather: 
        weather_tmp = weather
        return weather
    else: 
        weather_tmp['uptime'] = datetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")
        return weather_tmp


@app.route('/')
def homePage():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True, port=5269, host='0.0.0.0')