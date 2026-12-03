async function getWeather(params) {
    const response = await fetch("http://127.0.0.1:8000/weather")

    const data = await response.json();

    console.log(data)
}
getWeather();