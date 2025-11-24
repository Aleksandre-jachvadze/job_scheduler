const taskForm = document.getElementById("task-form");
const taskNameInput = document.getElementById("task-name");
const tasksContainer = document.getElementById("tasks");

taskForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const name = taskNameInput.value;
    await fetch("/api/tasks/create", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({name})
    });
    taskNameInput.value = "";
    fetchTasks();
});

async function fetchTasks() {
    const res = await fetch("/api/tasks");
    const tasks = await res.json();
    tasksContainer.innerHTML = "";
    tasks.forEach(t => {
        const div = document.createElement("div");
        div.classList.add("task");
        div.innerHTML = `<strong>${t.name}</strong> - <span class="status-${t.status}">${t.status}</span>
                         <div class="logs">${t.logs.join("<br>")}</div>`;
        div.addEventListener("click", () => {
            const logs = div.querySelector(".logs");
            logs.style.display = logs.style.display === "block" ? "none" : "block";
        });
        tasksContainer.appendChild(div);
    });
}

setInterval(fetchTasks, 5000);
fetchTasks();
