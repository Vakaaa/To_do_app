console.log("APP.JS LOADED: NEW VERSION");
const list = document.getElementById('list');


const stTotal = document.getElementById('stTotal');
const stDone  = document.getElementById('stDone');
const stDoing = document.getElementById('stDoing');
const stTodo  = document.getElementById('stTodo');

function updateStats() {
  if (!list) return;

  const tasks = [...list.querySelectorAll('.task')];
  const total = tasks.length;

  const done = tasks.filter(t => t.classList.contains('is-done')).length;

  // У тебя сейчас data-status: done/doing (ты сам так сделал в шаблоне)
  // Поэтому считаем "doing" по атрибуту
  const doing = tasks.filter(t => t.dataset.status === 'doing').length;

  // Если нет отдельного "todo", то пусть todo = 0 (или можешь считать как total-done-doing)
  const todo = 0;

  if (stTotal) stTotal.textContent = total;
  if (stDone)  stDone.textContent = done;
  if (stDoing) stDoing.textContent = doing;
  if (stTodo)  stTodo.textContent = todo;
}

updateStats();
