import openmeteo_requests
import pandas as pd
import requests_cache
from retry_requests import retry
from datetime import datetime, timezone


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
    "timezone": "auto"
}

responses = openmeteo.weather_api(url, params=params)
response = responses[0]

#data as variables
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
for i in range(5):
    print(f"tim: {i}")
    print("temp:", temperatures[i])
    print("feels lik:", feelsLike[i])
    print("rainprob:", rainProb[i])
