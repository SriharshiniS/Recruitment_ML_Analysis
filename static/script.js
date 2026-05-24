// ==============================================
// RECRUITMENT ANALYTICS JAVASCRIPT
// ==============================================

console.log("Recruitment Analytics Loaded Successfully");

// ==============================================
// BUTTON ANIMATION
// ==============================================

const buttons = document.querySelectorAll("button");

buttons.forEach((button) => {

    button.addEventListener("mouseover", () => {

        button.style.transform = "scale(1.03)";

    });

    button.addEventListener("mouseout", () => {

        button.style.transform = "scale(1)";

    });

});

// ==============================================
// FORM VALIDATION
// ==============================================

const forms = document.querySelectorAll("form");

forms.forEach((form) => {

    form.addEventListener("submit", (event) => {

        const inputs = form.querySelectorAll("input");

        let valid = true;

        inputs.forEach((input) => {

            if (input.value.trim() === "") {

                valid = false;

                input.style.border = "2px solid red";

            } else {

                input.style.border = "1px solid #ccc";

            }

        });

        if (!valid) {

            event.preventDefault();

            alert("Please fill all fields");

        }

    });

});

// ==============================================
// CARD HOVER EFFECT
// ==============================================

const cards = document.querySelectorAll(".job-card");

cards.forEach((card) => {

    card.addEventListener("mouseover", () => {

        card.style.transform = "translateY(-5px)";
        card.style.transition = "0.3s";

    });

    card.addEventListener("mouseout", () => {

        card.style.transform = "translateY(0px)";

    });

});

// ==============================================
// SCROLL ANIMATION
// ==============================================

window.addEventListener("scroll", () => {

    const scrollPosition = window.scrollY;

    console.log("Scroll Position:", scrollPosition);

});

// ==============================================
// DARK MODE TOGGLE
// ==============================================

function toggleDarkMode() {

    document.body.classList.toggle("dark-mode");

}

// ==============================================
// AUTO HIDE ALERTS
// ==============================================

setTimeout(() => {

    const alerts = document.querySelectorAll(".alert");

    alerts.forEach((alert) => {

        alert.style.display = "none";

    });

}, 4000);

// ==============================================
// LOADING EFFECT
// ==============================================

window.addEventListener("load", () => {

    document.body.classList.add("loaded");

});

// ==============================================
// SIMPLE SEARCH FILTER
// ==============================================

function filterJobs() {

    const input = document.getElementById("searchInput");

    const filter = input.value.toLowerCase();

    const cards = document.querySelectorAll(".job-card");

    cards.forEach((card) => {

        const title = card.innerText.toLowerCase();

        if (title.includes(filter)) {

            card.style.display = "";

        } else {

            card.style.display = "none";

        }

    });

}

// ==============================================
// SUCCESS MESSAGE
// ==============================================

function showSuccess(message) {

    alert(message);

}

// ==============================================
// API TEST FUNCTION
// ==============================================

async function testAPI() {

    const response = await fetch(
        "http://127.0.0.1:5001/"
    );

    const data = await response.json();

    console.log(data);

}

// ==============================================
// END OF SCRIPT
// ==============================================