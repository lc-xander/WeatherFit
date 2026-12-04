const forcastcont = document.getElementById("forecast-container");

async function getWeather() {
    const response = await fetch("http://127.0.0.1:8000/weather");

    const temp = document.getElementById("temp");
    const feelslike = document.getElementById("feelslike");

    const data = await response.json();

    const airesponse = document.getElementById("recommendations-container")

    airesponse.textContent = data.ai

    temp.textContent = `${data.weather.forcast[0].temperature.toFixed(1)} °C`;
    feelslike.textContent = `Feels like: ${data.weather.forcast[0].feelsLike.toFixed(1)} °C`;

    data.weather.forcast.forEach((hour, index) => {
        const card = document.createElement("div");

        card.classList.add("forecast-card");

        card.innerHTML = `
            <h3>${hour.hour}</h3>
            <p>${hour.temperature.toFixed(1)} °C</p>
            <p>Feels like: ${hour.feelsLike.toFixed(1)} °C</p>
            <p>Rain: ${hour.rainProb}%</p>
        `;

        forcastcont.appendChild(card);
    });
}

getWeather();