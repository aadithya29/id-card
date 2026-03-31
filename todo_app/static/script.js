document.getElementById("addBtn").addEventListener("click", addTask);

async function fetchTasks() {
    let res = await fetch('/get_tasks');
    let tasks = await res.json();

    let list = document.getElementById('taskList');
    list.innerHTML = '';

    tasks.forEach(task => {
        let li = document.createElement('li');

        li.innerHTML = `
            <span onclick="toggleTask(${task.id})" class="${task.completed ? 'completed' : ''}">
                ${task.task}
            </span>
            <button onclick="deleteTask(${task.id})">❌</button>
        `;

        list.appendChild(li);
    });
}

async function addTask() {
    let input = document.getElementById('taskInput');
    let task = input.value.trim();

    if (!task) return;

    await fetch('/add_task', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ task })
    });

    input.value = '';
    fetchTasks();
}

async function deleteTask(id) {
    await fetch(`/delete_task/${id}`, { method: 'DELETE' });
    fetchTasks();
}

async function toggleTask(id) {
    await fetch(`/toggle_task/${id}`, { method: 'PUT' });
    fetchTasks();
}

// Load tasks on page load
fetchTasks();