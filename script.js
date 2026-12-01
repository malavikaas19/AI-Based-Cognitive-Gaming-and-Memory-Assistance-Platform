// Load saved reminders
let reminders = JSON.parse(
    localStorage.getItem("reminders")
) || [];

function saveReminders() {
    localStorage.setItem(
        "reminders",
        JSON.stringify(reminders)
    );
}

// ADD REMINDER
function addReminder() {

    let title = document.getElementById("reminderTitle").value;
    let category = document.getElementById("reminderCategory").value;
    let time = document.getElementById("reminderTime").value;
    let note = document.getElementById("reminderNote").value;

    if (!title || !time) {
        alert("Please enter reminder title and time!");
        return;
    }

    reminders.push({
        id: Date.now(),
        title,
        category,
        time,
        note,
        done: false,
        notified: false,
        date: new Date().toLocaleDateString()
    });

    saveReminders();

    document.getElementById("reminderTitle").value = "";
    document.getElementById("reminderTime").value = "";
    document.getElementById("reminderNote").value = "";

    displayReminders();
}

// DISPLAY REMINDERS
function displayReminders() {

    let list = document.getElementById("reminderList");
    list.innerHTML = "";

    let today = new Date().toLocaleDateString();

    let todayReminders = reminders.filter(
        r => r.date === today
    );

    todayReminders.sort((a, b) =>
        a.time.localeCompare(b.time)
    );

    if (todayReminders.length === 0) {
        list.innerHTML = "<p>No reminders added yet.</p>";
    }

    todayReminders.forEach((r) => {

        let item = document.createElement("div");

        item.className = "reminder-item" +
            (r.done ? " done" : "");

        let title = document.createElement("strong");
        title.textContent = r.title;

        let details = document.createElement("p");
        details.textContent =
            "⏰ " + r.time + " | " + r.category;

        let note = document.createElement("p");
        note.textContent = r.note;

        let status = document.createElement("p");
        status.textContent = r.done
            ? "✓ Completed"
            : "Pending";

        let button = document.createElement("button");
        button.textContent = r.done
            ? "Undo"
            : "Mark Completed";

        button.onclick = () => toggleReminder(r.id);

        item.append(title, details, note, status, button);
        list.appendChild(item);
    });

    updateProgress();
}

// MARK COMPLETED
function toggleReminder(id) {

    let reminder = reminders.find(r => r.id === id);

    if (reminder) {
        reminder.done = !reminder.done;
        saveReminders();
        displayReminders();
    }
}

// UPDATE CAREGIVER PROGRESS
function updateProgress() {

    let today = new Date().toLocaleDateString();

    let todayReminders = reminders.filter(
        r => r.date === today
    );

    let completed = todayReminders.filter(
        r => r.done
    ).length;

    let remaining = todayReminders.length - completed;

    document.getElementById("completedCount").textContent =
        completed;

    document.getElementById("remainingCount").textContent =
        remaining;

    document.getElementById("progress").textContent =
        "Completed: " + completed +
        " / " + todayReminders.length;
}

// SAVE PATIENT DETAILS
function savePatient() {

    let patient = document.getElementById("patientName").value;
    let caregiver = document.getElementById("caregiverName").value;

    if (!patient || !caregiver) {
        alert("Please enter both names.");
        return;
    }

    localStorage.setItem("patient", patient);
    localStorage.setItem("caregiver", caregiver);

    document.getElementById("patientStatus").textContent =
        "✓ Patient: " + patient +
        " | Caregiver: " + caregiver;

    alert("Details saved successfully!");
}

// LOAD PATIENT
function loadPatient() {

    let patient = localStorage.getItem("patient");
    let caregiver = localStorage.getItem("caregiver");

    if (patient && caregiver) {
        document.getElementById("patientName").value = patient;
        document.getElementById("caregiverName").value = caregiver;

        document.getElementById("patientStatus").textContent =
            "✓ Patient: " + patient +
            " | Caregiver: " + caregiver;
    }
}

// CAREGIVER NOTES
function saveNote() {

    let note = document.getElementById("careNote").value.trim();

    if (!note) {
        alert("Please write a note.");
        return;
    }

    let notes = JSON.parse(
        localStorage.getItem("careNotes")
    ) || [];

    notes.push({
        text: note,
        date: new Date().toLocaleString()
    });

    localStorage.setItem(
        "careNotes",
        JSON.stringify(notes)
    );

    document.getElementById("careNote").value = "";

    displayNotes();
}

// DISPLAY NOTES
function displayNotes() {

    let notes = JSON.parse(
        localStorage.getItem("careNotes")
    ) || [];

    let box = document.getElementById("savedNotes");
    box.innerHTML = "<h4>Saved Notes</h4>";

    notes.slice().reverse().forEach(note => {

        let p = document.createElement("p");
        p.className = "reminder-item";
        p.textContent = note.date + " - " + note.text;

        box.appendChild(p);
    });
}

// BRAIN GAMES
function memoryGame() {

    let objects = ["🍎 Apple", "🚗 Car", "🌸 Flower", "🐘 Elephant"];

    alert("Remember these objects:\n\n" + objects.join("\n"));

    setTimeout(() => {
        let answer = prompt("Which object was in the list?");

        if (objects.some(o =>
            o.toLowerCase().includes((answer || "").toLowerCase())
        )) {
            alert("Correct! Well done.");
        } else {
            alert("Good try! Let's practise again.");
        }
    }, 100);
}

function colourGame() {
    alert("Which colour do you see?\n\n🔴 Red\n🟢 Green\n🔵 Blue");
}

function numberGame() {
    let answer = prompt("What is 2 + 3?");

    if (answer === "5") {
        alert("Correct! Great work.");
    } else {
        alert("Good try! Let's try again.");
    }
}

// NOTIFICATION CHECK
function checkReminders() {

    let now = new Date();
    let today = now.toLocaleDateString();

    reminders.forEach(r => {

        if (
            r.date === today &&
            r.time ===
            now.getHours().toString().padStart(2, "0") +
            ":" +
            now.getMinutes().toString().padStart(2, "0") &&
            !r.done &&
            !r.notified
        ) {

            alert("🔔 Reminder: " + r.title);

            r.notified = true;
            saveReminders();
        }
    });
}

// ASK FOR NOTIFICATION PERMISSION
if ("Notification" in window &&
    Notification.permission === "default") {

    Notification.requestPermission();
}

// INITIALIZE WEBSITE
displayReminders();
displayNotes();
loadPatient();

setInterval(checkReminders, 15000);