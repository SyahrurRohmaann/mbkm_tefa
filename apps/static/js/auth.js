document.addEventListener("DOMContentLoaded", function () {
    const registerForm = document.getElementById("registerForm");
    const loginForm = document.getElementById("loginForm");

    if (registerForm) {
        registerForm.addEventListener("submit", function () {
            const submitBtn = this.querySelector(".submit-btn");
            submitBtn.disabled = true;
            submitBtn.textContent = "Mendaftar...";
        });
    }

    if (loginForm) {
        loginForm.addEventListener("submit", function () {
            const submitBtn = this.querySelector(".submit-btn");
            submitBtn.disabled = true;
            submitBtn.textContent = "Login...";
        });
    }
});
