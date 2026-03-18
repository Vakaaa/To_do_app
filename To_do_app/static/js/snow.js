// Lightweight snow layer
const snow = document.getElementById('snow');
if (snow) {
  const FLAKES = 38;
  const rand = (min, max) => Math.random() * (max - min) + min;

  for (let i = 0; i < FLAKES; i++) {
    const f = document.createElement('div');
    f.className = 'flake';

    const size = rand(10, 22);
    f.style.left = rand(0, 100) + 'vw';
    f.style.fontSize = size + 'px';
    f.style.animationDuration = rand(7, 15) + 's';
    f.style.animationDelay = rand(0, 7) + 's';
    f.style.setProperty('--dx', rand(-14, 14) + 'vw');
    f.style.setProperty('--rot', rand(-220, 220) + 'deg');

    f.textContent = (Math.random() < 0.75) ? '❄️' : '✦';
    snow.appendChild(f);
  }
}
