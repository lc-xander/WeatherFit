import openmeteo_requests
import requests_cache
from retry_requests import retry
from datetime import datetime, timezone

def forcastget():

    #requeriments(api docs said that)
    cache_session = requests_cache.CachedSession(
        '.cache',
        expire_after=3600
    )

    retry_session = retry(
        cache_session,
        retries=5,
        backoff_factor=0.2
    )

    openmeteo = openmeteo_requests.Client(
        session=retry_session
    )
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 19.5312,
        "longitude": -96.9159,
        "hourly": [
            "temperature_2m",
            "apparent_temperature",
            "precipitation_probability"
        ],
        "timezone": "auto"
    }

    responses = openmeteo.weather_api(url, params=params)
    response = responses[0]

    #timing
    hourly = response.Hourly()
    temperatures = hourly.Variables(0).ValuesAsNumpy()
    feelsLike = hourly.Variables(1).ValuesAsNumpy()
    rainProb = hourly.Variables(2).ValuesAsNumpy()

    hourly= response.Hourly()
    timestamp = hourly.Time()
    first_hour = datetime.fromtimestamp(
        timestamp,
        tz=timezone.utc
    )
    #lists
    #forecasts
    times = response.Hourly().Time()
    interval = response.Hourly().Interval()

    forcast = []

    for i in range(5):
        timestamp = times + (i * interval)

        weather = {
            "hour": datetime.fromtimestamp(timestamp).strftime("%H:%M"),
            "temperature": float(temperatures[i]),
            "feelsLike": float(feelsLike[i]),
            "rainProb": float(rainProb[i])
        }

        forcast.append(weather)
    maxTemp = max(hour["temperature"] for hour in forcast )
    maxRain = max(hour["rainProb"] for hour in forcast)

    return {
        "forcast": forcast,
        "maxTemp": maxTemp,
        "maxRain": maxRain
    }
if __name__ == "__main__":
    data = forcastget()
    print(data)