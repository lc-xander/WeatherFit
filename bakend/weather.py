import openmeteo_requests
import requests_cache
from retry_requests import retry
from datetime import datetime, timedelta, timezone
import time
def forcastget():

    #requeriments(api docs said that)
    cache_session = requests_cache.CachedSession(
        "/tmp/weatherfit_cache",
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

    #lists
    #forecasts
    # Obtener tiempos
    times = hourly.Time()
    interval = hourly.Interval()

    # Zona horaria
    utc_offset = response.UtcOffsetSeconds()
    local_timezone = timezone(timedelta(seconds=utc_offset))

    # Calcular hora actual
    current_timestamp = int(time.time())

    start_index = max(
    0,
    (current_timestamp - times) // interval + 1
)

    # Forecast
    forcast = []
    end_index = min(start_index + 5, len(temperatures))
    for i in range(start_index, end_index):
        timestamp = times + (i * interval)

        weather = {
            "hour": datetime.fromtimestamp(
                timestamp,
                tz=local_timezone
            ).strftime("%H:%M"),
            "temperature": float(temperatures[i]),
            "feelsLike": float(feelsLike[i]),
            "rainProb": float(rainProb[i])
        }

        forcast.append(weather)
    if not forcast:
        raise RuntimeError("No forecast data available")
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