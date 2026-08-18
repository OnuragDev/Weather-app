import requests
def weatherapp(cityname , api_key):
    url = "http://api.openweathermap.org/data/2.5/weather"    

    params = {
        'q' : cityname,
        "appid" : api_key,
        "units" : "metric"

    }
    try:
        response = requests.get(url , params = params)
        data = response.json()

        if response.status_code == 200:
            weather_desc = data['weather'] [0] ['description']
            temp = data['main']["temp"]
            humidity = data['main']['humidity']
            return {
                "success" : True,
                "Weather description" : weather_desc.capitalize(),
                "temperature" : f"{temp} centigrade",
                "Humidity" : f"{humidity}%"
                }
        else:
            return {
                "success" : False,
                "message" : data.get("message", "City not found")

            }



    except Exception as e:
        return {
            "success" : False,
            "message" : str(e)
        }

result = weatherapp("Kolkata", "2ec8dd23784d7281edadca6e6392302b")
if __name__ == "__main__":
    if result["success"]:
        print(f"Weather in Kolkata:")
        print(f"Temperature: {result['temperature']}")
        print(f"Humidity: {result['Humidity']}")
        print(f"Description: {result['Weather description']}")
    else:
        print(f"error: {result['message']}")

