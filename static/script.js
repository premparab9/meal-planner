const generateBtn = document.getElementById("generateBtn");
const loading = document.getElementById("loading");
const results = document.getElementById("results");

generateBtn.addEventListener("click", async () => {

    results.innerHTML = "";
    loading.classList.remove("hidden");

    const budget = Number(document.getElementById("budget").value);

    const diet = document.getElementById("diet").value;

    const people = Number(document.getElementById("people").value);

    const cooking_time = Number(document.getElementById("time").value);

    const allergies = document
        .getElementById("allergies")
        .value
        .split(",")
        .map(item => item.trim())
        .filter(item => item !== "");

    const available_ingredients = document
        .getElementById("ingredients")
        .value
        .split(",")
        .map(item => item.trim())
        .filter(item => item !== "");

    try {

        const response = await fetch("/generate", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                budget,

                diet,

                people,

                cooking_time,

                allergies,

                available_ingredients

            })

        });

        const data = await response.json();

        loading.classList.add("hidden");

        if (!response.ok) {

            results.innerHTML = `
                <div class="result-card">
                    <h2>Error</h2>
                    <p>${data.detail}</p>
                </div>
            `;

            return;
        }

        let groceryHTML = "";

        data.grocery_list.forEach(item => {

            groceryHTML += `<li>${item}</li>`;

        });

        let substitutionHTML = "";

        data.substitutions.forEach(item => {

            substitutionHTML += `
                <li>
                    ${item.original}
                    →
                    ${item.substitute}
                    <br>
                    <small>${item.reason}</small>
                </li>
            `;

        });

        results.innerHTML = `

        <div class="result-card">

            <h2>🍳 Breakfast</h2>

            <p>${data.breakfast}</p>

        </div>

        <div class="result-card">

            <h2>🥗 Lunch</h2>

            <p>${data.lunch}</p>

        </div>

        <div class="result-card">

            <h2>🍽 Dinner</h2>

            <p>${data.dinner}</p>

        </div>

        <div class="result-card">

            <h2>🛒 Grocery List</h2>

            <ul>

            ${groceryHTML}

            </ul>

        </div>

        <div class="result-card">

            <h2>🔄 Substitutions</h2>

            <ul>

            ${substitutionHTML}

            </ul>

        </div>

        <div class="result-card">

            <h2>💰 Budget</h2>

            <p>

            Estimated Cost:

            ₹${data.estimated_cost}

            </p>

            <p class="${data.within_budget ? "success" : "fail"}">

            ${data.within_budget ? "✔ Within Budget" : "✖ Budget Exceeded"}

            </p>

            <br>

            <p>

            ${data.explanation}

            </p>

        </div>

        `;

    }

    catch (error) {

        loading.classList.add("hidden");

        results.innerHTML = `

        <div class="result-card">

        <h2>Error</h2>

        <p>

        Unable to connect to the AI service.

        </p>

        </div>

        `;

    }

});