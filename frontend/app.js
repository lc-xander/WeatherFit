async function getWeather(params) {
    const response = await fetch("http://127.0.0.1:8000/weather")
    const temp = document.getElementById("temp");
    const feelslike = document.getElementById("feelslike");
    const data = await response.json();
    
    temp.textContent = `${data.forcast[0].temperature.toFixed(1)} °C`;
    feelsLike.textContent =
    `Feels like: ${data.forcast[0].feelsLike.toFixed(1)} °C`;

    console.log(data)
}
getWeather();
