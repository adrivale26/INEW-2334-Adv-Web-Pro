const API_BASE = 'http://127.0.0.1:5000/api';

let currentRole = ""; 
let currentUsername = "";
let currentWorkouts = []
let updatedWorkoutId = null

//AUTHENTICATES REQUESTS
async function authFetch(endpoint, options = {}) {
  const token = localStorage.getItem('jwt_token');
  const headers = {
    'Content-Type': 'application/json',
    ...(token ? { 'Authorization': `Bearer ${token}` } : {})
  };

  const response = await fetch(`${API_BASE}${endpoint}`, {
    ...options,
    headers: { ...headers, ...options.headers }
  });

  if (response.status === 401) {
    alert('Session expired. Please log in again.');
    localStorage.removeItem('jwt_token');
    return null;
  }

  return response;
} 

console.log("JWT:", localStorage.getItem("jwt_token"));
//LOGIN SECTION
const loginButton = document.getElementById("login-btn")
const loginSection = document.getElementById("login-section")
const loginForm = document.getElementById("login-form")

loginButton.addEventListener("click", (event)=> {
  loginSection.classList.remove("hide-section")
  registerSection.classList.add("hide-section")
  dashboardSection.classList.add("hide-section")
})

loginForm.addEventListener("submit", async(event)=> {
   event.preventDefault()
   const username = document.getElementById("login-username").value; 
   const password = document.getElementById("login-password").value
   try {
    const response = await fetch(`${API_BASE}/auth/login`, {
      method: "POST",
      headers: {"Content-Type":  "application/json"},
      body: JSON.stringify({username, password})
    })
    const loginData = await response.json()
    if(response.ok) {
      localStorage.setItem("jwt_token", loginData.token);  //store token
      loginSection.classList.add("hide-section");
      dashboardSection.classList.remove("hide-section");
      loginForm.reset();
      alert("Login Success")
      await loadProfile();
      await loadWorkouts();
    } else {
      alert("Error: " + (loginData.error))
    }
   } catch(error){
    console.error(error)
    alert("Unable to login. Check your connection and try again")
   }
})



//REGISTER SECTION
const registerButton = document.getElementById("register-btn")
const registerSection = document.getElementById("register-section")
const registerForm = document.getElementById("register-form")

registerButton.addEventListener("click",(event)=> {
  loginSection.classList.add("hide-section")
  registerSection.classList.remove("hide-section")
})

registerForm.addEventListener("submit", async (event)=> {
  event.preventDefault()
  const username = document.getElementById("register-username").value
  const password = document.getElementById("register-password").value
  try {
    const response = await fetch(`${API_BASE}/auth/register`, {
      method: "POST",
      headers: {"Content-Type":  "application/json"},
      body: JSON.stringify({username, password}) 
    })
    const registerData = await response.json();
    if (response.ok) {
      registerSection.classList.add("hide-section")
      loginSection.classList.remove("hide-section")
      registerForm.reset();
    } else {
      alert("Error: " + (registerData.error))
    }
  } catch (error) {
    console.error(error)
    alert("Unable to register account. Check your connection and try again")
  }
})
//DASHBOARD SECTION
const dashboardSection = document.getElementById("dashboard-section");
const workoutForm = document.getElementById("add-workout-form");
const addButton = document.getElementById("create-workout");
const cancelButton = document.getElementById("cancel-btn")
const logoutButton = document.getElementById("logout-btn");
const workoutItems = document.getElementById("workout-items");
const WorkoutList = document.getElementById("workout-list");

//load user profile + display role & username
async function loadProfile() {
  try {
  const response = await authFetch('/auth/profile')
  if (!response) return;
  const profileData = await response.json();
  if(response.ok) {
    document.getElementById("profile-username").textContent =  profileData.user.username;
    document.getElementById("profile-role").textContent =  profileData.user.role;
    currentRole =  profileData.user.role
    currentUsername = profileData.user.username;
  } else {
    alert("Error " + profileData.error)
  }
} catch(error) {
  alert("Unable to load profile. Check your connection and try again.")
}}

//load workouts + delete option, only show usernames for admins
async function loadWorkouts() {
  try {
  const response = await authFetch('/workouts');
  if(!response) return; 
  const workoutData = await response.json();

  if (response.ok) {
    const container = document.getElementById("workout-items");
    currentWorkouts = workoutData.workouts
    container.innerHTML = workoutData.workouts.map(item =>
     ` <div class="card" id="item-${item.id}">
        <h3>${item.title}</h3>
        <ul>
        ${currentRole === "admin" ? `<li>Username:  ${item.user}</li>` : ""}
        <li>Date: ${item.date} </li>
        <li>Duration: ${item.duration} minutes</li>
        <li>Exercise(s): ${item.exercise} </li> 
        </ul>
        <br>
         ${item.user === currentUsername ? `<button onclick="deleteWorkout(${item.id})">Delete</button>` : ""}
        <button onclick="updateWorkout(${item.id})">Edit</button>
      </div>`
    ).join('')
  } else {
    alert("Unable to load workouts: " + workoutData.error)
    } 
  } catch(error) {
    console.error(error)
    alert("Unable to load workouts. Check your connection and try again")
  }}

//logout button
logoutButton.addEventListener("click", () => {
  localStorage.removeItem("jwt_token")
  dashboardSection.classList.add("hide-section")
  loginSection.classList.remove("hide-section")
  currentUsername= "";
  updatedWorkoutId = "";
  currentWorkouts = [];
  currentRole = "";

})

async function loggedIn() {
  if (!localStorage.getItem("jwt_token")) return;   // not logged in, show login as normal
  loginSection.classList.add("hide-section");
  dashboardSection.classList.remove("hide-section");
  await loadProfile();
  await loadWorkouts();
}
loggedIn();

//show workout form when user clicks "add workout"
addButton.addEventListener("click", () => {
  updatedWorkoutId = null;
  workoutForm.reset();
  workoutForm.classList.remove("hide-section");

});

cancelButton.addEventListener("click", () => {
  workoutForm.reset();
  updatedWorkoutId = null;
  workoutForm.classList.add("hide-section");
})

//users can only update their own workouts
async function updateWorkout(id) {
  const workout = currentWorkouts.find(work => work.id === id)
  if (!workout) return;
  document.getElementById("add-title").value = workout.title;
  document.getElementById("add-date").value = workout.date;
  document.getElementById("add-exercise").value = workout.exercise;
  document.getElementById("add-duration").value = workout.duration;
  updatedWorkoutId = id;

  workoutForm.classList.remove("hide-section")
};

//updates/adds workouts
workoutForm.addEventListener("submit", async(event) => {
  event.preventDefault();
  const title = document.getElementById("add-title").value;
  const date = document.getElementById("add-date").value;
  const exercise = document.getElementById("add-exercise").value;
  const duration = Number(document.getElementById("add-duration").value);

  const updatingWorkout = updatedWorkoutId !== null;  //updatedWorkoutId is the id of the workout that is being edited
  try {
  const response = await authFetch(updatingWorkout ? `/workouts/${updatedWorkoutId}`: `/workouts`, {
    method: updatingWorkout ? "PUT": "POST", //if updatingWorkout is true then set HTTP request to PUT, otherwise, POST
    body: JSON.stringify({ title, date, exercise, duration })
  });

   if(!response) return; 
   const data = await response.json();
   if (response.ok) {
    workoutForm.reset();
    workoutForm.classList.add("hide-section");
    updatedWorkoutId = null;
    workoutForm.reset()
    loadWorkouts();

  } else {
    alert("Error: " + data.error)
  } 
} catch(error) {
  alert("Unable to add workout" + error.message)
}
})


//delete workout
async function deleteWorkout(id) {
  try {
    const response = await authFetch( `/workouts/${id}`, {
    method: "DELETE"
    });
    if(!response) return;
    if(!response.ok) {
      const deleteData = await response.json()
      alert("Error: " + deleteData.error)
    } else {
      loadWorkouts();
    } }
    catch (error) {
      alert("Unable to delete workout. Check your connection and try again.")
    }};