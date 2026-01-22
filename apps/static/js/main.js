document.addEventListener("DOMContentLoaded", function () {
    // Auto-hide alert messages after 3 seconds
    const alerts = document.querySelectorAll(".alert");
    alerts.forEach((alert) => {
        setTimeout(() => {
            alert.classList.add("fade-out");
            setTimeout(() => {
                alert.remove();
            }, 500);
        }, 3000);
    });

    // Force refresh when navigating back
    window.addEventListener("pageshow", function (event) {
        if (event.persisted) {
            window.location.reload();
        }
    });

    window.addEventListener("popstate", function () {
        window.location.reload();
    });
});
