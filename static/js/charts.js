
// Chart instances storage
let charts = {
    status: null,
    daily: null,
    topItems: null
};

window.renderCharts = function (data) {
    if (!document.getElementById('orderStatusChart')) return;
    renderStatusChart(data.orderStatus);
    renderDailyChart(data.dailyOrders);
    renderTopItemsChart(data.topItems);
};

// Common Options
Chart.defaults.font.family = "'Inter', sans-serif";
Chart.defaults.color = '#64748B';

function renderStatusChart(statusData) {
    const ctx = document.getElementById('orderStatusChart').getContext('2d');

    if (charts.status) {
        charts.status.destroy();
    }

    const labels = Object.keys(statusData);
    const values = Object.values(statusData);

    // Doughnut with text
    charts.status = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels,
            datasets: [{
                data: values,
                backgroundColor: [
                    '#F59E0B', '#3B82F6', '#10B981', '#059669', '#EF4444'
                ],
                borderWidth: 0,
                hoverOffset: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '70%',
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        usePointStyle: true,
                        padding: 20
                    }
                }
            }
        }
    });
}

function renderDailyChart(dailyData) {
    const canvas = document.getElementById('dailyOrdersChart');
    const ctx = canvas.getContext('2d');

    if (charts.daily) {
        charts.daily.destroy();
    }

    // Gradient
    const gradient = ctx.createLinearGradient(0, 0, 0, 300);
    gradient.addColorStop(0, 'rgba(79, 70, 229, 0.4)');
    gradient.addColorStop(1, 'rgba(79, 70, 229, 0.0)');

    charts.daily = new Chart(ctx, {
        type: 'line',
        data: {
            labels: dailyData.labels,
            datasets: [{
                label: 'Orders',
                data: dailyData.data,
                borderColor: '#4F46E5',
                backgroundColor: gradient,
                borderWidth: 2,
                tension: 0.4,
                fill: true,
                pointRadius: 3,
                pointBackgroundColor: '#fff',
                pointBorderColor: '#4F46E5',
                pointBorderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: { borderDash: [2, 2], drawBorder: false },
                    ticks: { stepSize: 1 }
                },
                x: {
                    grid: { display: false }
                }
            }
        }
    });
}

function renderTopItemsChart(topItems) {
    const ctx = document.getElementById('topItemsChart').getContext('2d');

    if (charts.topItems) {
        charts.topItems.destroy();
    }

    const labels = topItems.map(item => item.name);
    const values = topItems.map(item => item.qty);

    charts.topItems = new Chart(ctx, {
        type: 'bar',
        indexAxis: 'y',
        data: {
            labels: labels,
            datasets: [{
                label: 'Qty Sold',
                data: values,
                backgroundColor: '#8B5CF6',
                borderRadius: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false }
            },
            scales: {
                x: {
                    grid: { borderDash: [2, 2], drawBorder: false },
                    ticks: { stepSize: 1 }
                },
                y: {
                    grid: { display: false }
                }
            }
        }
    });
}
