let students = JSON.parse(localStorage.getItem("students")) || [];

function saveStudents() {
    localStorage.setItem("students", JSON.stringify(students));
}

function displayStudents() {
    const table = document.getElementById("studentTable");
    const total = document.getElementById("totalStudents");

    if (!table) return;

    table.innerHTML = "";

    students.forEach((student, index) => {
        const row = document.createElement("tr");

        row.innerHTML = `
            <td>${student.id}</td>
            <td>${student.name}</td>
            <td>${student.regno}</td>
            <td>${student.department}</td>
            <td>
                <button class="btn btn-sm btn-danger"
                    onclick="deleteStudent(${index})">
                    Delete
                </button>
            </td>
        `;

        table.appendChild(row);
    });

    if (total) {
        total.textContent = students.length;
    }
}

function addStudent(event) {
    event.preventDefault();

    const id = document.getElementById("studentId").value.trim();
    const name = document.getElementById("name").value.trim();
    const regno = document.getElementById("regno").value.trim();
    const department = document.getElementById("department").value;

    if (students.some(student => student.id === id)) {
        alert("Student ID already exists!");
        return;
    }

    students.push({ id, name, regno, department });

    saveStudents();
    displayStudents();

    event.target.reset();
    alert("Student added successfully!");
}

function deleteStudent(index) {
    if (confirm("Are you sure you want to delete this student?")) {
        students.splice(index, 1);
        saveStudents();
        displayStudents();
    }
}

function searchStudents() {
    const search = document.getElementById("search");
    const table = document.getElementById("studentTable");

    if (!search || !table) return;

    const value = search.value.toLowerCase();

    Array.from(table.rows).forEach(row => {
        row.style.display = row.textContent.toLowerCase().includes(value)
            ? ""
            : "none";
    });
}

document.addEventListener("DOMContentLoaded", function () {
    displayStudents();

    const form = document.getElementById("studentForm");
    if (form) {
        form.addEventListener("submit", addStudent);
    }

    const search = document.getElementById("search");
    if (search) {
        search.addEventListener("input", searchStudents);
    }
});
