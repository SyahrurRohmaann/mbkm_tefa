document.addEventListener("DOMContentLoaded", function () {
    // Search functionality
    const searchInput = document.getElementById("searchInput");
    const table = document.getElementById("mahasiswaTable");

    if (searchInput && table) {
        searchInput.addEventListener("keyup", function () {
            const filter = this.value.toLowerCase();
            const rows = table.querySelectorAll("tbody tr");

            rows.forEach((row) => {
                const text = row.textContent.toLowerCase();
                row.style.display = text.includes(filter) ? "" : "none";
            });
        });
    }

    // Filter functionality
    const filterBtns = document.querySelectorAll(".filter-btn");

    if (filterBtns) {
        filterBtns.forEach((btn) => {
            btn.addEventListener("click", function () {
                filterBtns.forEach((b) => b.classList.remove("active"));
                this.classList.add("active");

                const filter = this.dataset.filter;
                const rows = document.querySelectorAll("tbody tr");

                rows.forEach((row) => {
                    if (filter === "all") {
                        row.style.display = "";
                    } else {
                        row.style.display = row.dataset.semester === filter ? "" : "none";
                    }
                });
            });
        });
    }
});
