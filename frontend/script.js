const API = window.location.origin
let token = localStorage.getItem("token")

let currentPage = 1
let filterStatus = "all"


// Protect dashboard
if (window.location.pathname === "/app" && !token) {
    window.location = "/"
}


// REGISTER
async function register() {

    const email = document.getElementById("reg_email").value
    const password = document.getElementById("reg_password").value

    await fetch(API + "/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password })
    })

    alert("Registered successfully")
    // 🔹 clear any old token
    localStorage.removeItem("token")

    window.location = "/"
}


// LOGIN
async function login() {

    const email = document.getElementById("email").value
    const password = document.getElementById("password").value

    const form = new URLSearchParams()

    form.append("username", email)
    form.append("password", password)

    const res = await fetch(API + "/login", {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        body: form
    })

    const data = await res.json()

    if (!data.access_token) {
        alert(data.detail || "Login failed")
        return
    }

    localStorage.setItem("token", data.access_token)
    token = data.access_token

    window.location = "/app"
}


// CREATE TASK
async function createTask() {

    const input = document.getElementById("task")
    const title = input.value

    if (!title) return

    await fetch(API + "/tasks", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + token
        },
        body: JSON.stringify({ title })
    })

    input.value = ""
    loadTasks()
}


// LOAD TASKS
async function loadTasks() {

    let url = API + "/tasks?page=" + currentPage

    if (filterStatus !== "all") {
        url += "&completed=" + filterStatus
    }

    const res = await fetch(url, {
        headers: {
            "Authorization": "Bearer " + token
        }
    })

    // 🔹 FIX: handle unauthorized response
    if (res.status === 401) {
        logout()
        return
    }

    const data = await res.json()

    // 🔹 FIX: prevent crash if response is not an array
    if (!Array.isArray(data)) {
        console.error("Unexpected response:", data)
        return
    }

    const list = document.getElementById("tasks")
    list.innerHTML = ""

    data.forEach(task => {

        const li = document.createElement("li")

        li.innerHTML = `
<div class="task-title">
<strong>${task.title}</strong>
<span>${task.completed ? "✅ Completed" : "⏳ Pending"}</span>
</div>

<div class="actions">
<button class="view" onclick="viewTask(${task.id})">View</button>
${task.completed ? "" : `<button class="complete" onclick="completeTask(${task.id})">Complete</button>`}
<button class="delete" onclick="deleteTask(${task.id})">Delete</button>
</div>
`

        list.appendChild(li)

    })
}


// DELETE TASK
async function deleteTask(id) {

    await fetch(API + "/tasks/" + id, {
        method: "DELETE",
        headers: {
            "Authorization": "Bearer " + token
        }
    })

    loadTasks()
}


// VIEW TASK
async function viewTask(id) {

    const res = await fetch(API + "/tasks/" + id, {
        headers: {
            "Authorization": "Bearer " + token
        }
    })

    const task = await res.json()

    alert("Task: " + task.title + "\nCompleted: " + task.completed)
}


// COMPLETE TASK
async function completeTask(id) {

    await fetch(API + "/tasks/" + id + "/complete", {
        method: "PUT",
        headers: {
            "Authorization": "Bearer " + token
        }
    })

    loadTasks()
}


// PAGINATION
function nextPage() {
    currentPage++
    loadTasks()
}

function prevPage() {
    if (currentPage > 1) {
        currentPage--
        loadTasks()
    }
}


// FILTER
function filterTasks(status) {

    filterStatus = status
    currentPage = 1
    loadTasks()

}


// LOGOUT
function logout() {

    localStorage.removeItem("token")
    window.location = "/"

}


// Auto load tasks
if (window.location.pathname === "/app") {
    loadTasks()
}