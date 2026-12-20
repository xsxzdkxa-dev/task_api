const taskList = document.getElementById("task-list");
const form = document.getElementById("task-form");
const titleInput = document.getElementById("title-input");
const prioritySelect = document.getElementById("priority-select");

async function loadTasks() {
  const response = await fetch("/tasks");
  const tasks = await response.json();
  taskList.innerHTML = "";

  for (const task of tasks) {
    const li = document.createElement("li");
    li.textContent = `${task.title} [${task.priority}] `;

    if (task.done) {
      li.style.textDecoration = "line-through";
    }

    const doneBtn = document.createElement("button");
    doneBtn.textContent = "Готово";
    doneBtn.addEventListener("click", async () => {
      await fetch(`/tasks/${task.id}/done`, { method: "PATCH" });
      await loadTasks();
    });

    const deleteBtn = document.createElement("button");
    deleteBtn.textContent = "Видалити";
    deleteBtn.addEventListener("click", async () => {
      await fetch(`/tasks/${task.id}`, { method: "DELETE" });
      await loadTasks();
    });

    li.appendChild(doneBtn);
    li.appendChild(deleteBtn);
    taskList.appendChild(li);
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const title = titleInput.value.trim();
  const priority = prioritySelect.value;

  await fetch("/tasks", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title, priority }),
  });

  titleInput.value = "";
  await loadTasks();
});

loadTasks();
