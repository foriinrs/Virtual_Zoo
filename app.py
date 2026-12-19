
import streamlit as st
import requests
from functools import lru_cache

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="WildWorld | Virtual Zoo",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# ANIMAL DATABASE
# =====================================================

ANIMALS = [
    {
        "id": 1,
        "name": "African Lion",
        "scientific": "Panthera leo",
        "category": "Mammals",
        "habitat": "African savannas and grasslands",
        "diet": "Carnivore",
        "lifespan": "10–15 years in the wild",
        "size": "1.4–2.5 meters",
        "description": "The African lion is one of the largest members of the cat family. Lions are social animals that live in groups called prides.",
        "fact": "Lions are the only big cats that naturally live in social groups.",
        "wiki": "Lion",
        "emoji": "🦁"
    },
    {
        "id": 2,
        "name": "African Elephant",
        "scientific": "Loxodonta africana",
        "category": "Mammals",
        "habitat": "African forests and savannas",
        "diet": "Herbivore",
        "lifespan": "60–70 years",
        "size": "Up to 4 meters tall",
        "description": "African elephants are the largest land animals on Earth. Their trunks are used for breathing, drinking, grasping, and communication.",
        "fact": "Elephants can recognize themselves in mirrors.",
        "wiki": "African bush elephant",
        "emoji": "🐘"
    },
    {
        "id": 3,
        "name": "Giant Panda",
        "scientific": "Ailuropoda melanoleuca",
        "category": "Mammals",
        "habitat": "Mountain forests of China",
        "diet": "Mostly bamboo",
        "lifespan": "Around 20 years in the wild",
        "size": "1.2–1.9 meters",
        "description": "Giant pandas are recognizable by their distinctive black-and-white fur. They spend much of their day eating bamboo.",
        "fact": "Pandas have an extended wrist bone that works like a thumb to help hold bamboo.",
        "wiki": "Giant panda",
        "emoji": "🐼"
    },
    {
        "id": 4,
        "name": "Bengal Tiger",
        "scientific": "Panthera tigris tigris",
        "category": "Mammals",
        "habitat": "Forests and grasslands of South Asia",
        "diet": "Carnivore",
        "lifespan": "10–15 years in the wild",
        "size": "Up to 3 meters long",
        "description": "The Bengal tiger is a powerful predator known for its orange coat and distinctive black stripes.",
        "fact": "Every tiger has a unique stripe pattern.",
        "wiki": "Bengal tiger",
        "emoji": "🐅"
    },
    {
        "id": 5,
        "name": "Red Fox",
        "scientific": "Vulpes vulpes",
        "category": "Mammals",
        "habitat": "Forests, grasslands, and cities",
        "diet": "Omnivore",
        "lifespan": "2–5 years in the wild",
        "size": "45–90 cm body length",
        "description": "Red foxes are adaptable mammals known for their reddish fur, bushy tails, and excellent hearing.",
        "fact": "Foxes have an excellent sense of hearing that helps them locate prey.",
        "wiki": "Red fox",
        "emoji": "🦊"
    },
    {
        "id": 6,
        "name": "Blue Whale",
        "scientific": "Balaenoptera musculus",
        "category": "Mammals",
        "habitat": "Oceans worldwide",
        "diet": "Krill",
        "lifespan": "80–90 years",
        "size": "Up to 30 meters long",
        "description": "The blue whale is the largest animal known to have ever lived. Despite its enormous size, it feeds mainly on tiny shrimp-like animals.",
        "fact": "Blue whales are the largest animals known to have existed on Earth.",
        "wiki": "Blue whale",
        "emoji": "🐋"
    },
    {
        "id": 7,
        "name": "Bald Eagle",
        "scientific": "Haliaeetus leucocephalus",
        "category": "Birds",
        "habitat": "Near lakes, rivers, and coastal areas",
        "diet": "Carnivore",
        "lifespan": "20–30 years",
        "size": "Up to 2.3 meters wingspan",
        "description": "The bald eagle is a large bird of prey with a white head and dark brown body.",
        "fact": "Bald eagles have extremely powerful eyesight.",
        "wiki": "Bald eagle",
        "emoji": "🦅"
    },
    {
        "id": 8,
        "name": "Emperor Penguin",
        "scientific": "Aptenodytes forsteri",
        "category": "Birds",
        "habitat": "Antarctica",
        "diet": "Fish, squid, and krill",
        "lifespan": "15–20 years",
        "size": "Up to 1.2 meters tall",
        "description": "Emperor penguins are the tallest and heaviest penguin species. They are specially adapted to survive Antarctica's freezing conditions.",
        "fact": "Male emperor penguins incubate eggs on their feet under a warm fold of skin.",
        "wiki": "Emperor penguin",
        "emoji": "🐧"
    },
    {
        "id": 9,
        "name": "Scarlet Macaw",
        "scientific": "Ara macao",
        "category": "Birds",
        "habitat": "Central and South American rainforests",
        "diet": "Fruits, nuts, and seeds",
        "lifespan": "40–50 years",
        "size": "Up to 90 cm long",
        "description": "Scarlet macaws are colorful parrots with brilliant red, yellow, and blue feathers.",
        "fact": "Macaws use their strong beaks to crack hard nuts and seeds.",
        "wiki": "Scarlet macaw",
        "emoji": "🦜"
    },
    {
        "id": 10,
        "name": "Green Sea Turtle",
        "scientific": "Chelonia mydas",
        "category": "Reptiles",
        "habitat": "Tropical and subtropical oceans",
        "diet": "Mostly seagrass and algae as adults",
        "lifespan": "60–70 years or more",
        "size": "Up to 1.5 meters",
        "description": "Green sea turtles are marine reptiles that spend most of their lives in the ocean.",
        "fact": "Green sea turtles can migrate thousands of kilometers between feeding and nesting areas.",
        "wiki": "Green sea turtle",
        "emoji": "🐢"
    },
    {
        "id": 11,
        "name": "Komodo Dragon",
        "scientific": "Varanus komodoensis",
        "category": "Reptiles",
        "habitat": "Indonesian islands",
        "diet": "Carnivore",
        "lifespan": "Around 30 years",
        "size": "Up to 3 meters long",
        "description": "The Komodo dragon is the world's largest living lizard. It is native to several Indonesian islands.",
        "fact": "Komodo dragons can detect chemical signals using their forked tongues.",
        "wiki": "Komodo dragon",
        "emoji": "🦎"
    },
    {
        "id": 12,
        "name": "Chameleon",
        "scientific": "Chamaeleonidae",
        "category": "Reptiles",
        "habitat": "Africa, Madagascar, and parts of Asia",
        "diet": "Mostly insects",
        "lifespan": "Varies by species",
        "size": "Varies by species",
        "description": "Chameleons are reptiles famous for their independently moving eyes, long tongues, and color-changing skin.",
        "fact": "Chameleons change color for communication and temperature regulation, not just camouflage.",
        "wiki": "Chameleon",
        "emoji": "🦎"
    },
    {
        "id": 13,
        "name": "Poison Dart Frog",
        "scientific": "Dendrobatidae",
        "category": "Amphibians",
        "habitat": "Central and South American rainforests",
        "diet": "Small insects",
        "lifespan": "Varies by species",
        "size": "2–6 cm",
        "description": "Poison dart frogs are small, brightly colored amphibians. Some species produce powerful skin toxins.",
        "fact": "Their bright colors can warn predators that they may be toxic.",
        "wiki": "Poison dart frog",
        "emoji": "🐸"
    },
    {
        "id": 14,
        "name": "Axolotl",
        "scientific": "Ambystoma mexicanum",
        "category": "Amphibians",
        "habitat": "Freshwater lakes and canals in Mexico",
        "diet": "Small aquatic animals",
        "lifespan": "10–15 years",
        "size": "15–30 cm",
        "description": "Axolotls are unusual salamanders that retain their juvenile features throughout adulthood.",
        "fact": "Axolotls can regenerate lost limbs and repair several types of tissue.",
        "wiki": "Axolotl",
        "emoji": "🐸"
    },
    {
        "id": 15,
        "name": "Clownfish",
        "scientific": "Amphiprioninae",
        "category": "Fish",
        "habitat": "Tropical coral reefs",
        "diet": "Omnivore",
        "lifespan": "6–10 years",
        "size": "Up to 18 cm",
        "description": "Clownfish are small marine fish with orange and white markings. They live in a close relationship with sea anemones.",
        "fact": "Clownfish can change sex as part of their social reproductive system.",
        "wiki": "Amphiprioninae",
        "emoji": "🐠"
    },
    {
        "id": 16,
        "name": "Great White Shark",
        "scientific": "Carcharodon carcharias",
        "category": "Fish",
        "habitat": "Temperate coastal oceans",
        "diet": "Carnivore",
        "lifespan": "70 years or more",
        "size": "Up to 6 meters or more",
        "description": "Great white sharks are large predatory fish with powerful senses and streamlined bodies.",
        "fact": "Sharks have existed for hundreds of millions of years.",
        "wiki": "Great white shark",
        "emoji": "🦈"
    },
    {
        "id": 17,
        "name": "Monarch Butterfly",
        "scientific": "Danaus plexippus",
        "category": "Insects",
        "habitat": "North and Central America",
        "diet": "Nectar",
        "lifespan": "Several weeks to months",
        "size": "9–10 cm wingspan",
        "description": "Monarch butterflies are recognized by their orange and black wings. They are famous for long-distance seasonal migrations.",
        "fact": "Some monarch generations travel thousands of kilometers during migration.",
        "wiki": "Monarch butterfly",
        "emoji": "🦋"
    },
    {
        "id": 18,
        "name": "Goliath Beetle",
        "scientific": "Goliathus",
        "category": "Insects",
        "habitat": "Tropical African forests",
        "diet": "Tree sap, fruit, and plant material",
        "lifespan": "Varies by species",
        "size": "Up to 11 cm long",
        "description": "Goliath beetles are among the heaviest insects in the world. They have large bodies and strong legs.",
        "fact": "Some Goliath beetle larvae can become remarkably heavy for an insect.",
        "wiki": "Goliathus",
        "emoji": "🪲"
    }
]


# =====================================================
# WIKIPEDIA IMAGE RETRIEVAL
# =====================================================

@st.cache_data(ttl=86400, show_spinner=False)
def get_animal_image(wiki_title):

    url = (
        "https://en.wikipedia.org/api/rest_v1/page/summary/"
        + requests.utils.quote(wiki_title, safe="")
    )

    try:

        response = requests.get(
            url,
            headers={
                "User-Agent": "WildWorldVirtualZoo/1.0 (Educational Project)"
            },
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        return data.get("thumbnail", {}).get("source")

    except (requests.RequestException, ValueError):
        return None


@st.cache_data(ttl=3600, show_spinner=False)
def get_all_animals():

    results = []

    for animal in ANIMALS:

        item = animal.copy()
        item["image"] = get_animal_image(item["wiki"])

        results.append(item)

    return results


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

@import url(
'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Outfit:wght@400;500;600;700;800&display=swap'
);

:root {
    --green: #234b35;
    --dark: #14291e;
    --accent: #c7df8b;
    --muted: #758078;
}

html {
    scroll-behavior: smooth;
}

.stApp {
    background: #f8faf6;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #edf3e9;
}

[data-testid="stSidebar"] h1 {
    color: #234b35;
    font-family: 'Outfit', sans-serif;
    font-weight: 800;
}

[data-testid="stSidebar"] p {
    color: #617263;
}

.hero {
    background:
        linear-gradient(
            90deg,
            rgba(10, 32, 21, 0.94),
            rgba(10, 32, 21, 0.62)
        ),
        url("https://images.unsplash.com/photo-1472396961693-142e6e269027?auto=format&fit=crop&w=1800&q=85");

    background-size: cover;
    background-position: center;

    padding: 65px 45px;
    border-radius: 18px;
    color: white;
    margin-bottom: 30px;
}

.hero-label {
    display: inline-block;
    background: rgba(255,255,255,0.15);
    padding: 9px 15px;
    border-radius: 30px;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;
}

.hero h1 {
    font-family: 'Outfit', sans-serif;
    font-size: clamp(35px, 5vw, 65px);
    line-height: 1.1;
    font-weight: 800;
    margin: 25px 0;
    color: white;
}

.hero h1 span {
    color: #c7df8b;
}

.hero p {
    font-size: 15px;
    line-height: 1.8;
    color: #e1e9df;
    max-width: 600px;
}

.section-title {
    color: #234b35;
    font-family: 'Outfit', sans-serif;
    font-size: 34px;
    font-weight: 800;
    margin-top: 35px;
}

.section-subtitle {
    color: #758078;
    font-size: 14px;
    margin-bottom: 25px;
}

.animal-card-title {
    color: #234b35;
    font-family: 'Outfit', sans-serif;
    font-size: 22px;
    font-weight: 800;
}

.scientific {
    color: #929b92;
    font-size: 12px;
    font-style: italic;
}

.category-label {
    background: #eaf1e8;
    color: #456d47;
    display: inline-block;
    padding: 5px 11px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 700;
}

.fact-box {
    background: #eaf1e8;
    padding: 18px;
    border-radius: 12px;
    border-left: 4px solid #6c9662;
    margin: 15px 0;
}

.fact-box p {
    color: #234b35;
    line-height: 1.7;
}

.about-box {
    background: #edf3e9;
    border-radius: 15px;
    padding: 30px;
    margin-top: 40px;
}

.about-box h2 {
    color: #234b35;
    font-family: 'Outfit', sans-serif;
}

.about-box p {
    color: #647267;
    line-height: 1.9;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 14px;
    border-color: #e5ebe2;
    background: white;
}

div[data-testid="stVerticalBlockBorderWrapper"] img {
    border-radius: 9px;
}

.stButton button {
    border-radius: 8px;
    font-weight: 600;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# LOAD DATA
# =====================================================

with st.spinner("🌿 Discovering the animal kingdom..."):
    animals = get_all_animals()


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.title("🌿 WildWorld")

    st.caption("Explore the Animal Kingdom")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Select a page",
        [
            "🏠 Home",
            "🦁 Explore Animals",
            "🌍 About WildWorld"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Animal Categories")

    categories = [
        "All Animals",
        "Mammals",
        "Birds",
        "Reptiles",
        "Amphibians",
        "Fish",
        "Insects"
    ]

    category = st.selectbox(
        "Choose a category",
        categories
    )

    st.divider()

    st.info(
        "Discover. Learn. Appreciate Nature. 🌱"
    )


# =====================================================
# HOME PAGE
# =====================================================

if page == "🏠 Home":

    st.markdown("""
    <div class="hero">

        <span class="hero-label">
            🌎 DISCOVER THE WONDERS OF NATURE
        </span>

        <h1>
            The World of Animals,<br>
            <span>All in One Place.</span>
        </h1>

        <p>
            From the deepest oceans to the highest mountains,
            discover extraordinary creatures and learn what
            makes every species unique.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Welcome to WildWorld</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Your journey into the animal kingdom starts here.'
        '</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Animal Species", f"{len(animals)}+")

    with col2:
        st.metric("Animal Categories", "6")

    with col3:
        st.metric("Discoveries", "∞")

    st.divider()

    st.markdown("## ⭐ Featured Animals")

    featured = [
        animals[0],
        animals[10],
        animals[13],
        animals[5],
        animals[7],
        animals[16]
    ]

    cols = st.columns(3)

    for index, animal in enumerate(featured):

        with cols[index % 3]:

            with st.container(border=True):

                if animal["image"]:
                    st.image(
                        animal["image"],
                        use_container_width=True
                    )
                else:
                    st.markdown(
                        f"<h1 style='text-align:center'>"
                        f"{animal['emoji']}</h1>",
                        unsafe_allow_html=True
                    )

                st.markdown(
                    f"### {animal['name']}"
                )

                st.caption(animal["scientific"])

                st.write(animal["description"])

    st.markdown("## 🌱 Why Explore WildWorld?")

    st.write("""
    Our planet is home to an extraordinary variety of life.
    Every species has unique adaptations, behaviors, and
    ecological roles.

    WildWorld makes discovering this biodiversity easier
    through an interactive educational experience.
    """)


# =====================================================
# EXPLORE ANIMALS PAGE
# =====================================================

elif page == "🦁 Explore Animals":

    st.markdown(
        '<div class="section-title">Meet the Animals</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Explore fascinating creatures from every corner of our planet.'
        '</div>',
        unsafe_allow_html=True
    )

    search = st.text_input(
        "🔍 Search for an animal",
        placeholder="Enter an animal name, scientific name, or habitat..."
    )

    # Filter animals
    filtered_animals = []

    for animal in animals:

        matches_category = (
            category == "All Animals"
            or animal["category"] == category
        )

        keyword = search.strip().lower()

        searchable_text = " ".join([
            animal["name"],
            animal["scientific"],
            animal["category"],
            animal["habitat"],
            animal["diet"]
        ]).lower()

        matches_search = keyword in searchable_text

        if matches_category and matches_search:
            filtered_animals.append(animal)

    st.caption(
        f"Showing {len(filtered_animals)} of {len(animals)} animals"
    )

    st.divider()

    if not filtered_animals:

        st.warning(
            "No animals found. Try another search or category."
        )

    else:

        columns = st.columns(3)

        for index, animal in enumerate(filtered_animals):

            with columns[index % 3]:

                with st.container(border=True):

                    # Animal image
                    if animal["image"]:

                        st.image(
                            animal["image"],
                            use_container_width=True
                        )

                    else:

                        st.markdown(
                            f"<div style='text-align:center;"
                            f"font-size:90px;padding:25px'>"
                            f"{animal['emoji']}</div>",
                            unsafe_allow_html=True
                        )

                    st.markdown(
                        f'<span class="category-label">'
                        f'{animal["category"]}</span>',
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f"### {animal['name']}"
                    )

                    st.markdown(
                        f'<p class="scientific">'
                        f'{animal["scientific"]}</p>',
                        unsafe_allow_html=True
                    )

                    st.write(animal["description"])

                    st.markdown(
                        f"🍃 **Diet:** {animal['diet']}"
                    )

                    with st.expander("Discover More"):

                        st.markdown("#### Animal Information")

                        st.write(
                            f"🌍 **Habitat:** {animal['habitat']}"
                        )

                        st.write(
                            f"🍃 **Diet:** {animal['diet']}"
                        )

                        st.write(
                            f"⏳ **Lifespan:** {animal['lifespan']}"
                        )

                        st.write(
                            f"📏 **Size:** {animal['size']}"
                        )

                        st.divider()

                        st.markdown("#### 💡 Did You Know?")

                        st.info(animal["fact"])


# =====================================================
# ABOUT PAGE
# =====================================================

elif page == "🌍 About WildWorld":

    st.markdown(
        '<div class="section-title">About WildWorld</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="about-box">

        <h2>Every Creature Has a Story Worth Knowing.</h2>

        <p>
            WildWorld is an educational virtual zoo designed
            to introduce people to the incredible diversity
            of life on Earth.
        </p>

        <p>
            From enormous mammals to tiny insects, our goal
            is to make learning about animals engaging,
            accessible, and enjoyable.
        </p>

        <p>
            Discover different species, understand their
            habitats, explore their adaptations, and learn
            why protecting biodiversity matters.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Our Educational Goals")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 🌿 Biodiversity")

        st.write(
            "Understand the variety of living organisms "
            "and their importance in ecosystems."
        )

        st.markdown("### 🔬 Scientific Knowledge")

        st.write(
            "Learn scientific names, animal classifications, "
            "adaptations, and biological characteristics."
        )

    with col2:

        st.markdown("### 🌍 Conservation")

        st.write(
            "Develop awareness of endangered species "
            "and environmental protection."
        )

        st.markdown("### 📚 Education")

        st.write(
            "Make animal education more accessible "
            "through interactive digital experiences."
        )


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center;padding:25px 0">

        <h3 style="color:#234b35">
            🌿 WildWorld
        </h3>

        <p style="color:#758078">
            Discover. Learn. Appreciate Nature.
        </p>

        <small style="color:#929b92">
            © 2026 WildWorld Virtual Zoo.
            Educational project.
        </small>

    </div>
    """,
    unsafe_allow_html=True
)
