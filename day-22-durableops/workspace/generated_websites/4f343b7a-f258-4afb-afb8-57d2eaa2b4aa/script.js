document.addEventListener('DOMContentLoaded', function() {
  const data = {
    city: 'Sample City',
    temperature: 22,
    humidity: 55,
    wind: 12,
    forecast: [
      { day: 'Mon', temp: 21, icon: '☀️' },
      { day: 'Tue', temp: 19, icon: '🌤️' },
      { day: 'Wed', temp: 18, icon: '☁️' },
      { day: 'Thu', temp: 20, icon: '🌧️' },
      { day: 'Fri', temp: 22, icon: '☀️' }
    ]
  };

  // Populate current weather
  document.getElementById('city').textContent = data.city;
  document.getElementById('temperature').textContent = `${data.temperature}°C`;
  document.getElementById('humidity').textContent = `Humidity: ${data.humidity}%`;
  document.getElementById('wind').textContent = `Wind: ${data.wind} km/h`;

  // Populate forecast
  const grid = document.getElementById('forecast-grid');
  data.forecast.forEach(item => {
    const card = document.createElement('div');
    card.className = 'forecast-card';
    card.innerHTML = `
      <div class='day'>${item.day}</div>
      <div class='icon'>${item.icon}</div>
      <div class='temp'>${item.temp}°C</div>
    `;
    // Simple interaction: toggle highlight on click
    card.addEventListener('click', () => {
      card.classList.toggle('active');
    });
    grid.appendChild(card);
  });
});