
const departmentData = JSON.parse(
    document.getElementById("department-data").textContent
);

const departmentLabels = departmentData.map(
    item => item.department
);

const departmentCounts = departmentData.map(
    item => item.count
);

const chartCanvas = document.getElementById("departmentChart");

if (chartCanvas && departmentLabels.length > 0) {

    new Chart(chartCanvas, {

        type: "doughnut",

        data: {
            labels: departmentLabels,

            datasets: [{
                label: "Number of Students",

                data: departmentCounts,

                backgroundColor: [
                    "#9333ea",
                    "#a855f7",
                    "#c084fc",
                    "#7e22ce",
                    "#d8b4fe",
                    "#6b21a8"
                ],

                borderColor: "#ffffff",
                borderWidth: 3,
                borderRadius: 5,
                hoverOffset: 8
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: "65%",

            plugins: {
                legend: {
                    position: "bottom",

                    labels: {
                        usePointStyle: true,
                        padding: 12,

                        font: {
                            size: 11
                        }
                    }
                },

                title: {
                    display: true,
                    text: "Department Distribution"
                }
            }
        }

    });
}
