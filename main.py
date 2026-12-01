import openmeteo_requests
import pandas as pd
import requests_cache
from retry_requests import retry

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
print("conectado")

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 19.5312,
    "longitude": -96.9159,
    "hourly": [
        "temperature_2m",
        "apparent_temperature",
        "precipitation_probability"
    ],
    "timezone": "GMT"
}

responses = openmeteo.weather_api(url, params=params)
response = responses[0]

hourly = response.Hourly()

temperatures = hourly.Variables(0).ValuesAsNumpy()

print("temperature is", temperatures)
print("fisrt temperature is", temperatures[0])