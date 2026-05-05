from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from datetime import datetime
import json

app = Flask(__name__)
app.secret_key = "chefathome-demo-secret"

CHEFS = [
    {
        "id": 1,
        "name": "Marco Rossi",
        "cuisine": "Italiana",
        "flag": "🇮🇹",
        "specialties": ["Pasta fresca", "Risotto", "Pesce"],
        "rating": 4.9,
        "price_per_hour": 120,
        "bio": "Chef stellato con 15 anni di esperienza nella cucina italiana tradizionale e creativa.",
        "photo": "chef1",
    },
    {
        "id": 2,
        "name": "Pierre Dubois",
        "cuisine": "Francese",
        "flag": "🇫🇷",
        "specialties": ["Haute cuisine", "Patisserie", "Sauces"],
        "rating": 4.8,
        "price_per_hour": 140,
        "bio": "Formato al Cordon Bleu di Parigi, porta l'eleganza della cucina francese direttamente a casa tua.",
        "photo": "chef2",
    },
    {
        "id": 3,
        "name": "Yuki Tanaka",
        "cuisine": "Giapponese",
        "flag": "🇯🇵",
        "specialties": ["Sushi", "Ramen", "Kaiseki"],
        "rating": 5.0,
        "price_per_hour": 160,
        "bio": "Master sushi chef da Tokyo con 20 anni di esperienza. Porta l'arte kaiseki nelle case europee.",
        "photo": "chef3",
    },
    {
        "id": 4,
        "name": "Sofia García",
        "cuisine": "Spagnola",
        "flag": "🇪🇸",
        "specialties": ["Tapas", "Paella", "Pintxos"],
        "rating": 4.7,
        "price_per_hour": 110,
        "bio": "Originaria di San Sebastián, patria della cucina molecolare e dei migliori pintxos del mondo.",
        "photo": "chef4",
    },
    {
        "id": 5,
        "name": "Amara Diallo",
        "cuisine": "Africana Fusion",
        "flag": "🌍",
        "specialties": ["Tagine", "Jollof", "Spezie esotiche"],
        "rating": 4.8,
        "price_per_hour": 100,
        "bio": "Specialista di cucine africane e fusion mediterranea con ingredienti esotici selezionati.",
        "photo": "chef5",
    },
    {
        "id": 6,
        "name": "Lena Weber",
        "cuisine": "Nordica & Vegan",
        "flag": "🇩🇪",
        "specialties": ["Plant-based", "Gluten-free", "Raw food"],
        "rating": 4.9,
        "price_per_hour": 115,
        "bio": "Pioniera della cucina plant-based in Europa. Specializzata in menu vegani, keto e gluten-free.",
        "photo": "chef6",
    },
]

RECIPES = [
    {
        "id": 1,
        "title": "Risotto al Tartufo Nero",
        "cuisine": "Italiana",
        "diet": ["vegetariano"],
        "time": 35,
        "difficulty": "Media",
        "image_emoji": "🍚",
        "description": "Un classico risotto mantecato con tartufo nero pregiato delle Marche.",
        "premium": False,
    },
    {
        "id": 2,
        "title": "Salmone Glassato al Miso",
        "cuisine": "Giapponese",
        "diet": ["gluten-free"],
        "time": 25,
        "difficulty": "Facile",
        "image_emoji": "🐟",
        "description": "Filetto di salmone selvaggio marinato nel miso bianco e grigliato a perfezione.",
        "premium": False,
    },
    {
        "id": 3,
        "title": "Bowl Keto Avocado & Uova",
        "cuisine": "Internazionale",
        "diet": ["keto", "gluten-free", "vegetariano"],
        "time": 15,
        "difficulty": "Facile",
        "image_emoji": "🥑",
        "description": "Bowl proteica ricca di grassi buoni, perfetta per chi segue una dieta chetogenica.",
        "premium": False,
    },
    {
        "id": 4,
        "title": "Tagine di Agnello con Albicocche",
        "cuisine": "Africana",
        "diet": ["gluten-free"],
        "time": 90,
        "difficulty": "Media",
        "image_emoji": "🫕",
        "description": "Stufato marocchino lento con spezie aromatiche, albicocche secche e mandorle tostate.",
        "premium": True,
    },
    {
        "id": 5,
        "title": "Masterclass: Pasta Fresca Fatta in Casa",
        "cuisine": "Italiana",
        "diet": ["vegetariano"],
        "time": 60,
        "difficulty": "Media",
        "image_emoji": "🍝",
        "description": "Video masterclass esclusiva con Chef Marco: impara a fare tagliatelle e ravioli da zero.",
        "premium": True,
    },
    {
        "id": 6,
        "title": "Burger Vegan di Lenticchie",
        "cuisine": "Internazionale",
        "diet": ["vegan", "gluten-free"],
        "time": 30,
        "difficulty": "Facile",
        "image_emoji": "🌿",
        "description": "Hamburger 100% vegetale con lenticchie rosse, spezie e salsa tahini fatta in casa.",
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
        flash("Chef non trovato.", "error")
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
        booking["chef_name"] = chef["name"] if chef else "N/D"
        BOOKINGS.append(booking)
        flash(f"Prenotazione confermata! Il tuo chef {booking['chef_name']} ti contatterà entro 24 ore.", "success")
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
        flash("Messaggio inviato! Ti risponderemo entro 24 ore.", "success")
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
