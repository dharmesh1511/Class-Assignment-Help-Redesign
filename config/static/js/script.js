document.addEventListener("DOMContentLoaded", function () {
    console.log("Class Assignment Help website loaded successfully!");

    // Password visibility toggle for login & register forms
    document.querySelectorAll(".password-toggle").forEach(function (button) {
        button.addEventListener("click", function () {
            const targetId = button.getAttribute("data-target");
            const input = document.getElementById(targetId);
            const icon = button.querySelector("i");
            if (!input) return;

            const isPassword = input.type === "password";
            input.type = isPassword ? "text" : "password";
            if (icon) {
                icon.classList.toggle("bi-eye", !isPassword);
                icon.classList.toggle("bi-eye-slash", isPassword);
            }
        });
    });

    // Client-side filter & search for Orders List page
    const filterContainer = document.getElementById("orderStatusFilters");
    const searchInput = document.getElementById("orderSearchInput");
    const rows = Array.from(document.querySelectorAll("#ordersTable .order-row"));
    const countLabel = document.getElementById("ordersCountLabel");
    const noMatches = document.getElementById("noFilterMatches");
    const resetBtn = document.getElementById("resetOrderFilters");

    if (rows.length > 0 && (filterContainer || searchInput)) {
        let activeStatus = "all";

        function applyOrderFilters() {
            const query = searchInput ? searchInput.value.trim().toLowerCase() : "";
            let visibleCount = 0;

            rows.forEach(function (row) {
                const rowStatus = row.getAttribute("data-status") || "";
                const rowSearch = row.getAttribute("data-search") || "";
                const matchesStatus = activeStatus === "all" || rowStatus === activeStatus;
                const matchesQuery = !query || rowSearch.includes(query);
                const visible = matchesStatus && matchesQuery;

                row.classList.toggle("d-none", !visible);
                if (visible) visibleCount += 1;
            });

            if (countLabel) {
                countLabel.textContent = "Showing " + visibleCount + " of " + rows.length + " sample orders";
            }
            if (noMatches) {
                noMatches.classList.toggle("d-none", visibleCount > 0);
            }
        }

        if (filterContainer) {
            filterContainer.querySelectorAll(".filter-pill").forEach(function (pill) {
                pill.addEventListener("click", function () {
                    filterContainer.querySelectorAll(".filter-pill").forEach(function (p) {
                        p.classList.remove("active");
                    });
                    pill.classList.add("active");
                    activeStatus = pill.getAttribute("data-filter") || "all";
                    applyOrderFilters();
                });
            });
        }

        if (searchInput) {
            searchInput.addEventListener("input", applyOrderFilters);
        }

        if (resetBtn) {
            resetBtn.addEventListener("click", function () {
                activeStatus = "all";
                if (searchInput) searchInput.value = "";
                if (filterContainer) {
                    filterContainer.querySelectorAll(".filter-pill").forEach(function (p) {
                        p.classList.toggle("active", p.getAttribute("data-filter") === "all");
                    });
                }
                applyOrderFilters();
            });
        }
    }
});
