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