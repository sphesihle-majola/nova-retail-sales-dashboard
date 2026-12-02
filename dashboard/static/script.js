
Chart.defaults.color = "#94a3b8";
Chart.defaults.borderColor = "#334155";

// Store chart objects
let monthlyChart;
let branchChart;
let categoryChart;
let productRevenueChart;
let productUnitsChart;

// Format currency
function formatCurrency(value) {
    return "R" + Number(value).toLocaleString("en-US", {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
}

// Retrieve filtered data
async function loadCharts(branch = "All", category = "All") {

    const response = await fetch(
        `/api/charts?branch=${encodeURIComponent(branch)}&category=${encodeURIComponent(category)}`
    );

    if (!response.ok) {
        throw new Error("Unable to retrieve dashboard data");
    }

    const data = await response.json();
    renderInsights(data.insights || {});
    // Update KPI cards
    document.getElementById("totalRevenue").textContent =
        formatCurrency(data.kpis.total_revenue);

    document.getElementById("totalTransactions").textContent =
        data.kpis.total_transactions.toLocaleString("en-US");

    document.getElementById("totalUnits").textContent =
        data.kpis.total_units.toLocaleString("en-US");

    document.getElementById("averageTransaction").textContent =
        formatCurrency(data.kpis.average_transaction);

    // Remove previous charts
    if (monthlyChart) monthlyChart.destroy();
    if (branchChart) branchChart.destroy();
    if (categoryChart) categoryChart.destroy();
    if (productRevenueChart) productRevenueChart.destroy();
    if (productUnitsChart) productUnitsChart.destroy();

    // Monthly revenue chart
    monthlyChart = new Chart(
        document.getElementById("monthlyChart"), {

        type: "line",

        data: {
            labels: data.monthly.map(item => item.month),

            datasets: [{
                label: "Monthly Revenue (R)",
                data: data.monthly.map(item => item.revenue),
                borderColor: "#60a5fa",
                backgroundColor: "rgba(96, 165, 250, 0.15)",
                fill: true,
                tension: 0.3
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false
        }
    });

    // Branch revenue chart
    branchChart = new Chart(
        document.getElementById("branchChart"), {

        type: "bar",

        data: {
            labels: data.branches.map(item => item.branch),

            datasets: [{
                label: "Branch Revenue (R)",
                data: data.branches.map(item => item.revenue),
                backgroundColor: "#60a5fa",
                borderRadius: 5
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });

    // Category revenue chart
    categoryChart = new Chart(
        document.getElementById("categoryChart"), {

        type: "doughnut",

        data: {
            labels: data.categories.map(item => item.category),

            datasets: [{
                data: data.categories.map(item => item.revenue),

                backgroundColor: data.categories.map(item =>
                    item.category === "Electronics"
                        ? "#60a5fa"
                        : "#2dd4bf"
                ),

                borderWidth: 0
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            plugins: {
                legend: {
                    position: "bottom"
                }
            }
        }
    });

    // Product revenue chart
    productRevenueChart = new Chart(
        document.getElementById("productRevenueChart"), {

        type: "bar",

        data: {
            labels: data.product_revenue.map(item => item.product),

            datasets: [{
                label: "Product Revenue (R)",
                data: data.product_revenue.map(item => item.revenue),
                backgroundColor: "#60a5fa",
                borderRadius: 5
            }]
        },

        options: {
            indexAxis: "y",
            responsive: true,
            maintainAspectRatio: false,

            scales: {
                x: {
                    beginAtZero: true
                }
            }
        }
    });

    // Product units sold chart
    productUnitsChart = new Chart(
        document.getElementById("productUnitsChart"), {

        type: "bar",

        data: {
            labels: data.product_units.map(item => item.product),

            datasets: [{
                label: "Units Sold",
                data: data.product_units.map(item => item.units),
                backgroundColor: "#2dd4bf",
                borderRadius: 5
            }]
        },

        options: {
            indexAxis: "y",
            responsive: true,
            maintainAspectRatio: false,

            scales: {
                x: {
                    beginAtZero: true
                }
            }
        }
    });
}

// Handle dashboard updates
async function updateDashboard() {

    const branchFilter = document.getElementById("branchFilter");
    const categoryFilter = document.getElementById("categoryFilter");
    const errorMessage = document.getElementById("errorMessage");

    branchFilter.disabled = true;
    categoryFilter.disabled = true;
    errorMessage.textContent = "";

    try {
        await loadCharts(
            branchFilter.value,
            categoryFilter.value
        );

    } catch (error) {
        errorMessage.textContent = error.message;
        console.error(error);

    } finally {
        branchFilter.disabled = false;
        categoryFilter.disabled = false;
    }
}

// Listen for filter changes
document.getElementById("branchFilter")
    .addEventListener("change", updateDashboard);

document.getElementById("categoryFilter")
    .addEventListener("change", updateDashboard);

// Initial dashboard load
updateDashboard();

// Convert a month into a readable name
function formatMonth(month) {

    return new Date(month + "-01T00:00:00")
        .toLocaleDateString("en-US", {
            month: "long",
            year: "numeric"
        });
}

// Display automated business insights
function renderInsights(insights) {

    const grid = document.getElementById("insightsGrid");
    const recommendations =
        document.getElementById("recommendationsList");

    grid.replaceChildren();
    recommendations.replaceChildren();

    // Create an insight card
    function addCard(title, value, description) {

        const card = document.createElement("div");
        card.className = "insight-card";

        const heading = document.createElement("h3");
        heading.textContent = title;

        const result = document.createElement("h4");
        result.textContent = value;

        const details = document.createElement("p");
        details.textContent = description;

        card.append(heading, result, details);
        grid.appendChild(card);
    }

    // Create a recommendation
    function addRecommendation(message) {

        const item = document.createElement("li");
        item.textContent = message;
        recommendations.appendChild(item);
    }

    // Leading branch
    if (insights.top_branch) {

        const branch = insights.top_branch;

        addCard(
            "Leading Branch",
            branch.name,
            `${formatCurrency(branch.revenue)} — ` +
            `${branch.percentage}% of selected revenue.`
        );
    }

    // Highest revenue month
    if (insights.best_month) {

        const month = insights.best_month;

        addCard(
            "Highest Revenue Month",
            formatMonth(month.month),
            formatCurrency(month.revenue)
        );
    }

    // Lowest revenue month
    if (insights.worst_month) {

        const month = insights.worst_month;

        addCard(
            "Lowest Revenue Month",
            formatMonth(month.month),
            formatCurrency(month.revenue)
        );

        addRecommendation(
            `Investigate factors behind lower revenue in ` +
            `${formatMonth(month.month)} using real business data.`
        );
    }

    // Leading revenue product
    if (insights.top_product) {

        const product = insights.top_product;

        addCard(
            "Leading Revenue Product",
            product.name,
            `${formatCurrency(product.revenue)} — ` +
            `${product.percentage}% of selected revenue.`
        );

        if (product.percentage > 50) {

            addRecommendation(
                `Review revenue concentration in ${product.name} ` +
                `within the selected sales data.`
            );
        }
    }

    // Most units sold
    if (insights.most_sold_product) {

        const product = insights.most_sold_product;

        addCard(
            "Most Units Sold",
            product.product,
            `${product.units} units sold.`
        );

        addRecommendation(
            `Review inventory requirements for ${product.product} ` +
            `against stock availability and actual demand.`
        );
    }

    if (!grid.children.length) {
        grid.textContent = "No sales insights available.";
    }

    if (!recommendations.children.length) {
        addRecommendation("Insufficient data for recommendations.");
    }
}