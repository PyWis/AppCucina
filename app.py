from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from datetime import datetime
import json

app = Flask(__name__)
app.secret_key = "chefathome-demo-secret"

CHEFS = [
    {
        "id": 1,
        "name": "Marco Rossi",
        "cuisine": "Italian",
        "flag": "🇮🇹",
        "specialties": ["Fresh pasta", "Risotto", "Fish"],
        "rating": 4.9,
        "price_per_hour": 120,
        "bio": "Michelin-starred chef with 15 years of experience in traditional and creative Italian cuisine.",
        "photo": "chef1",
    },
    {
        "id": 2,
        "name": "Pierre Dubois",
        "cuisine": "French",
        "flag": "🇫🇷",
        "specialties": ["Haute cuisine", "Patisserie", "Sauces"],
        "rating": 4.8,
        "price_per_hour": 140,
        "bio": "Trained at Le Cordon Bleu in Paris, he brings the elegance of French cuisine directly to your home.",
        "photo": "chef2",
    },
    {
        "id": 3,
        "name": "Yuki Tanaka",
        "cuisine": "Japanese",
        "flag": "🇯🇵",
        "specialties": ["Sushi", "Ramen", "Kaiseki"],
        "rating": 5.0,
        "price_per_hour": 160,
        "bio": "Master sushi chef from Tokyo with 20 years of experience. Brings the art of kaiseki into European homes.",
        "photo": "chef3",
    },
    {
        "id": 4,
        "name": "Sofia García",
        "cuisine": "Spanish",
        "flag": "🇪🇸",
        "specialties": ["Tapas", "Paella", "Pintxos"],
        "rating": 4.7,
        "price_per_hour": 110,
        "bio": "Originally from San Sebastián, birthplace of molecular cuisine and the world's finest pintxos.",
        "photo": "chef4",
    },
    {
        "id": 5,
        "name": "Amara Diallo",
        "cuisine": "African Fusion",
        "flag": "🌍",
        "specialties": ["Tagine", "Jollof", "Exotic spices"],
        "rating": 4.8,
        "price_per_hour": 100,
        "bio": "Specialist in African and Mediterranean fusion cuisines with hand-picked exotic ingredients.",
        "photo": "chef5",
    },
    {
        "id": 6,
        "name": "Lena Weber",
        "cuisine": "Nordic & Vegan",
        "flag": "🇩🇪",
        "specialties": ["Plant-based", "Gluten-free", "Raw food"],
        "rating": 4.9,
        "price_per_hour": 115,
        "bio": "Pioneer of plant-based cuisine in Europe. Specialised in vegan, keto and gluten-free menus.",
        "photo": "chef6",
    },
]

RECIPES = [
    {
        "id": 1,
        "title": "Black Truffle Risotto",
        "cuisine": "Italian",
        "diet": ["vegetarian"],
        "time": 35,
        "difficulty": "Medium",
        "image_emoji": "🍚",
        "description": "A classic creamy risotto with prized black truffle from the Marche region.",
        "premium": False,
    },
    {
        "id": 2,
        "title": "Miso-Glazed Salmon",
        "cuisine": "Japanese",
        "diet": ["gluten-free"],
        "time": 25,
        "difficulty": "Easy",
        "image_emoji": "🐟",
        "description": "Wild salmon fillet marinated in white miso and grilled to perfection.",
        "premium": False,
    },
    {
        "id": 3,
        "title": "Keto Avocado & Egg Bowl",
        "cuisine": "International",
        "diet": ["keto", "gluten-free", "vegetarian"],
        "time": 15,
        "difficulty": "Easy",
        "image_emoji": "🥑",
        "description": "Protein-rich bowl packed with healthy fats, perfect for those following a ketogenic diet.",
        "premium": False,
    },
    {
        "id": 4,
        "title": "Lamb Tagine with Apricots",
        "cuisine": "African",
        "diet": ["gluten-free"],
        "time": 90,
        "difficulty": "Medium",
        "image_emoji": "🫕",
        "description": "Slow Moroccan stew with aromatic spices, dried apricots and toasted almonds.",
        "premium": True,
    },
    {
        "id": 5,
        "title": "Masterclass: Homemade Fresh Pasta",
        "cuisine": "Italian",
        "diet": ["vegetarian"],
        "time": 60,
        "difficulty": "Medium",
        "image_emoji": "🍝",
        "description": "Exclusive video masterclass with Chef Marco: learn to make tagliatelle and ravioli from scratch.",
        "premium": True,
    },
    {
        "id": 6,
        "title": "Lentil Vegan Burger",
        "cuisine": "International",
        "diet": ["vegan", "gluten-free"],
        "time": 30,
        "difficulty": "Easy",
        "image_emoji": "🌿",
        "description": "100% plant-based burger with red lentils, spices and homemade tahini sauce.",
        "premium": False,
    },
]

BOOKINGS = []


@app.route("/")
def index():
    return render_template("index.html", chefs=CHEFS[:3], recipes=RECIPES[:3])


@app.route("/chefs")
def chefs():
    cuisine_filter = request.args.get("cuisine", "")
    filtered = CHEFS
    if cuisine_filter:
        filtered = [c for c in CHEFS if cuisine_filter.lower() in c["cuisine"].lower()]
    return render_template("chefs.html", chefs=filtered, filter=cuisine_filter)


@app.route("/chef/<int:chef_id>")
def chef_detail(chef_id):
    chef = next((c for c in CHEFS if c["id"] == chef_id), None)
    if not chef:
        flash("Chef not found.", "error")
        return redirect(url_for("chefs"))
    return render_template("chef_detail.html", chef=chef)


@app.route("/book", methods=["GET", "POST"])
def book():
    chefs_list = CHEFS
    if request.method == "POST":
        booking = {
            "id": len(BOOKINGS) + 1,
            "name": request.form.get("name"),
            "email": request.form.get("email"),
            "phone": request.form.get("phone"),
            "chef_id": int(request.form.get("chef_id", 0)),
            "date": request.form.get("date"),
            "time": request.form.get("time"),
            "guests": request.form.get("guests"),
            "diet": request.form.getlist("diet"),
            "notes": request.form.get("notes", ""),
            "created_at": datetime.now().isoformat(),
        }
        chef = next((c for c in CHEFS if c["id"] == booking["chef_id"]), None)
        booking["chef_name"] = chef["name"] if chef else "N/A"
        BOOKINGS.append(booking)
        flash(f"Booking confirmed! Your chef {booking['chef_name']} will contact you within 24 hours.", "success")
        return redirect(url_for("booking_confirmation", booking_id=booking["id"]))
    preselected = request.args.get("chef_id", "")
    return render_template("book.html", chefs=chefs_list, preselected=preselected)


@app.route("/booking/<int:booking_id>")
def booking_confirmation(booking_id):
    booking = next((b for b in BOOKINGS if b["id"] == booking_id), None)
    if not booking:
        return redirect(url_for("index"))
    chef = next((c for c in CHEFS if c["id"] == booking["chef_id"]), None)
    return render_template("booking_confirmation.html", booking=booking, chef=chef)


@app.route("/recipes")
def recipes():
    diet_filter = request.args.get("diet", "")
    show_premium = request.args.get("premium", "false") == "true"
    filtered = RECIPES
    if diet_filter:
        filtered = [r for r in filtered if diet_filter in r["diet"]]
    if not show_premium:
        filtered = [r for r in filtered if not r["premium"]]
    return render_template("recipes.html", recipes=filtered, diet_filter=diet_filter, show_premium=show_premium)


@app.route("/premium")
def premium():
    return render_template("premium.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        flash("Message sent! We will get back to you within 24 hours.", "success")
        return redirect(url_for("contact"))
    return render_template("contact.html")


@app.route("/api/chefs")
def api_chefs():
    return jsonify(CHEFS)


@app.route("/api/recipes")
def api_recipes():
    return jsonify(RECIPES)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
