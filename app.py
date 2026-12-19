
from flask import Flask, render_template, jsonify
import requests
from functools import lru_cache

app = Flask(__name__)

# Animal database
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
        "description": "The African lion is one of the largest "
                       "members of the cat family. Lions are social "
                       "animals that live in groups called prides.",
        "fact": "Lions are the only big cats that naturally "
                "live in social groups.",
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
        "description": "African elephants are the largest "
                       "land animals on Earth. Their trunks "
                       "are used for breathing, drinking, "
                       "grasping, and communicating.",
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
        "lifespan": "20 years in the wild",
        "size": "1.2–1.9 meters",
        "description": "Giant pandas are recognizable by "
                       "their distinctive black-and-white fur. "
                       "They spend much of their day eating bamboo.",
        "fact": "Pandas have an extended wrist bone that "
                "works like a thumb to help hold bamboo.",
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
        "description": "The Bengal tiger is a powerful "
                       "predator known for its orange coat "
                       "and distinctive black stripes.",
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
        "description": "Red foxes are adaptable mammals "
                       "known for their reddish fur, bushy "
                       "tails, and excellent hearing.",
        "fact": "Foxes can use Earth's magnetic field "
                "to help locate prey.",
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
        "description": "The blue whale is the largest "
                       "animal known to have ever lived. "
                       "Despite its enormous size, it feeds "
                       "mainly on tiny shrimp-like animals.",
        "fact": "A blue whale's heart can weigh hundreds "
                "of kilograms.",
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
        "description": "The bald eagle is a large bird "
                       "of prey with a white head and "
                       "dark brown body.",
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
        "description": "Emperor penguins are the tallest "
                       "and heaviest penguin species. They "
                       "are specially adapted to survive "
                       "Antarctica's freezing conditions.",
        "fact": "Male emperor penguins incubate eggs "
                "on their feet under a warm fold of skin.",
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
        "description": "Scarlet macaws are colorful parrots "
                       "with brilliant red, yellow, and "
                       "blue feathers.",
        "fact": "Macaws use their strong beaks to crack "
                "hard nuts and seeds.",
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
        "description": "Green sea turtles are marine "
                       "reptiles that spend most of their "
                       "lives in the ocean.",
        "fact": "Green sea turtles can migrate thousands "
                "of kilometers between feeding and nesting areas.",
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
        "lifespan": "30 years",
        "size": "Up to 3 meters long",
        "description": "The Komodo dragon is the world's "
                       "largest living lizard. It is native "
                       "to several Indonesian islands.",
        "fact": "Komodo dragons can detect chemical signals "
                "using their forked tongues.",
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
        "description": "Chameleons are reptiles famous "
                       "for their independently moving eyes, "
                       "long tongues, and color-changing skin.",
        "fact": "Chameleons change color for communication "
                "and temperature regulation, not just camouflage.",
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
        "description": "Poison dart frogs are small, "
                       "brightly colored amphibians. "
                       "Some species produce powerful "
                       "skin toxins.",
        "fact": "Their bright colors can warn predators "
                "that they may be toxic.",
        "wiki": "Poison dart frog",
        "emoji": "🐸"
    },
    {
        "id": 14,
        "name": "Axolotl",
        "scientific": "Ambystoma mexicanum",
        "category": "Amphibians",
        "habitat": "Freshwater lakes in Mexico",
        "diet": "Small aquatic animals",
        "lifespan": "10–15 years",
        "size": "15–30 cm",
        "description": "Axolotls are unusual salamanders "
                       "that retain their juvenile features "
                       "throughout adulthood.",
        "fact": "Axolotls can regenerate lost limbs "
                "and repair several types of tissue.",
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
        "description": "Clownfish are small marine fish "
                       "with orange and white markings. "
                       "They live in a close relationship "
                       "with sea anemones.",
        "fact": "Clownfish can change sex as part of "
                "their social reproductive system.",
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
        "description": "Great white sharks are large "
                       "predatory fish with powerful "
                       "senses and streamlined bodies.",
        "fact": "Sharks have existed for hundreds "
                "of millions of years.",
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
        "description": "Monarch butterflies are recognized "
                       "by their orange and black wings. "
                       "They are famous for long-distance "
                       "seasonal migrations.",
        "fact": "Some monarch generations travel thousands "
                "of kilometers during migration.",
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
        "description": "Goliath beetles are among the "
                       "heaviest insects in the world. "
                       "They have large bodies and strong legs.",
        "fact": "Some Goliath beetle larvae can become "
                "remarkably heavy for an insect.",
        "wiki": "Goliathus",
        "emoji": "🪲"
    }
]


# Retrieve an animal photograph from Wikipedia.
@lru_cache(maxsize=100)
def get_animal_image(wiki_title):

    url = (
        "https://en.wikipedia.org/api/rest_v1/page/summary/"
        + requests.utils.quote(wiki_title, safe="")
    )

    try:
        response = requests.get(
            url,
            headers={"User-Agent": "VirtualZooLearningApp/1.0"},
            timeout=8
        )

        response.raise_for_status()
        data = response.json()

        return data.get("thumbnail", {}).get("source")

    except requests.RequestException:
        return None


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/animals")
def get_animals():

    results = []

    for animal in ANIMALS:
        item = animal.copy()
        item["image"] = get_animal_image(item["wiki"])
        results.append(item)

    return jsonify(results)


@app.route("/api/animals/<int:animal_id>")
def get_animal(animal_id):

    animal = next(
        (a for a in ANIMALS if a["id"] == animal_id),
        None
    )

    if animal is None:
        return jsonify({"error": "Animal not found"}), 404

    result = animal.copy()
    result["image"] = get_animal_image(result["wiki"])

    return jsonify(result)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
