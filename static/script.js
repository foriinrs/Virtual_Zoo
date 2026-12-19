
const animalGrid = document.getElementById("animalGrid");
const searchInput = document.getElementById("searchInput");
const filterButtons = document.querySelectorAll(".filter-btn");
const noResults = document.getElementById("noResults");

const modal = document.getElementById("animalModal");
const modalBody = document.getElementById("modalBody");
const closeModal = document.getElementById("closeModal");

let animals = [];
let selectedCategory = "All";


// Load animal information from Flask
async function loadAnimals() {

    try {

        const response = await fetch("/api/animals");

        if (!response.ok) {
            throw new Error("Unable to retrieve animals.");
        }

        animals = await response.json();

        document.getElementById("animalCount").textContent =
            animals.length + "+";

        displayAnimals(animals);

    } catch (error) {

        animalGrid.innerHTML = `
            <div class="loading">
                <h3>Unable to load animals</h3>
                <p>Please check your internet connection and refresh.</p>
            </div>
        `;

        console.error(error);
    }
}


// Display animal cards
function displayAnimals(data) {

    animalGrid.innerHTML = "";

    noResults.style.display =
        data.length === 0 ? "block" : "none";

    data.forEach(animal => {

        const card = document.createElement("article");

        card.className = "animal-card";

        card.innerHTML = `

            <div class="animal-image">

                <span class="animal-emoji">
                    ${animal.emoji}
                </span>

                <span class="category-tag">
                    ${animal.category}
                </span>

                ${animal.image ? `
                    <img
                        src="${animal.image}"
                        alt="${animal.name}"
                        loading="lazy"
                        onerror="this.remove()"
                    >
                ` : ""}

            </div>

            <div class="animal-info">

                <h3>${animal.name}</h3>

                <div class="scientific-name">
                    ${animal.scientific}
                </div>

                <p class="animal-description">
                    ${animal.description}
                </p>

                <div class="card-bottom">

                    <span class="animal-diet">
                        🍃 ${animal.diet}
                    </span>

                    <span class="learn-more">
                        Explore →
                    </span>

                </div>

            </div>
        `;

        card.addEventListener("click", () => {
            openAnimalDetails(animal.id);
        });

        animalGrid.appendChild(card);

    });

}


// Search and category filtering
function filterAnimals() {

    const keyword = searchInput.value
        .toLowerCase()
        .trim();

    const filtered = animals.filter(animal => {

        const matchesCategory =
            selectedCategory === "All" ||
            animal.category === selectedCategory;

        const matchesSearch =

            animal.name.toLowerCase().includes(keyword) ||

            animal.scientific.toLowerCase().includes(keyword) ||

            animal.category.toLowerCase().includes(keyword) ||

            animal.habitat.toLowerCase().includes(keyword);

        return matchesCategory && matchesSearch;

    });

    displayAnimals(filtered);

}


// Search listener
searchInput.addEventListener("input", filterAnimals);


// Category filter listeners
filterButtons.forEach(button => {

    button.addEventListener("click", () => {

        filterButtons.forEach(btn => {
            btn.classList.remove("active");
        });

        button.classList.add("active");

        selectedCategory = button.dataset.category;

        filterAnimals();

    });

});


// Open animal detail popup
function openAnimalDetails(id) {

    const animal = animals.find(item => item.id === id);

    if (!animal) return;

    modalBody.innerHTML = `

        ${animal.image ? `
            <img
                src="${animal.image}"
                class="modal-image"
                alt="${animal.name}"
                onerror="this.style.display='none'"
            >
        ` : `
            <div class="modal-image"
                 style="display:grid;place-items:center;font-size:100px">
                ${animal.emoji}
            </div>
        `}

        <div class="modal-details">

            <span class="eyebrow">
                ${animal.category.toUpperCase()}
            </span>

            <h2>${animal.name}</h2>

            <div class="scientific-name">
                ${animal.scientific}
            </div>

            <p>${animal.description}</p>

            <h3>Animal Information</h3>

            <div class="detail-grid">

                <div class="detail-item">
                    <span>🌍 Habitat</span>
                    <strong>${animal.habitat}</strong>
                </div>

                <div class="detail-item">
                    <span>🍃 Diet</span>
                    <strong>${animal.diet}</strong>
                </div>

                <div class="detail-item">
                    <span>⏳ Lifespan</span>
                    <strong>${animal.lifespan}</strong>
                </div>

                <div class="detail-item">
                    <span>📏 Size</span>
                    <strong>${animal.size}</strong>
                </div>

            </div>

            <h3>Did You Know?</h3>

            <div class="fun-fact">
                💡 ${animal.fact}
            </div>

        </div>
    `;

    modal.classList.add("show");

    document.body.style.overflow = "hidden";

}


// Close modal
function hideModal() {

    modal.classList.remove("show");

    document.body.style.overflow = "";

}


closeModal.addEventListener("click", hideModal);


// Close when clicking outside
modal.addEventListener("click", event => {

    if (event.target === modal) {
        hideModal();
    }

});


// Close using Escape key
document.addEventListener("keydown", event => {

    if (event.key === "Escape") {
        hideModal();
    }

});


// Initialize website
loadAnimals();
