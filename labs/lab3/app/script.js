const USERS = [
    {
        username: "student",
        password: "Password123!",
        displayName: "Анна Нагорнова",
    },
];

const loginCard = document.getElementById("login-card");
const dashboard = document.getElementById("dashboard");
const form = document.getElementById("login-form");
const usernameInput = document.getElementById("username");
const passwordInput = document.getElementById("password");
const errorMessage = document.getElementById("error-message");
const userName = document.getElementById("user-name");

function setFieldError(input, text) {
    const error = document.getElementById(`${input.id}-error`);
    error.textContent = text;
    input.setAttribute("aria-invalid", text ? "true" : "false");
}

function clearErrors() {
    errorMessage.hidden = true;
    errorMessage.textContent = "";
    setFieldError(usernameInput, "");
    setFieldError(passwordInput, "");
}

function showDashboard(user) {
    loginCard.hidden = true;
    dashboard.hidden = false;
    userName.textContent = user.displayName;
    sessionStorage.setItem("tpo_user", user.username);
}

function showLogin() {
    dashboard.hidden = true;
    loginCard.hidden = false;
    form.reset();
    clearErrors();
    usernameInput.focus();
    sessionStorage.removeItem("tpo_user");
}

form.addEventListener("submit", (event) => {
    event.preventDefault();
    clearErrors();

    const username = usernameInput.value.trim();
    const password = passwordInput.value;
    let valid = true;

    if (!username) {
        setFieldError(usernameInput, "Введите логин");
        valid = false;
    }

    if (!password) {
        setFieldError(passwordInput, "Введите пароль");
        valid = false;
    }

    if (!valid) {
        return;
    }

    const user = USERS.find(
        (item) => item.username === username && item.password === password,
    );

    if (!user) {
        errorMessage.textContent = "Неверный логин или пароль";
        errorMessage.hidden = false;
        passwordInput.value = "";
        passwordInput.focus();
        return;
    }

    showDashboard(user);
});

document.getElementById("logout-button").addEventListener("click", showLogin);

const savedUser = sessionStorage.getItem("tpo_user");
const currentUser = USERS.find((item) => item.username === savedUser);
if (currentUser) {
    showDashboard(currentUser);
}
