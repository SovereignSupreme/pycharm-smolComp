from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "change-this-to-some-random-string"

# Simple i18n labels for navigation + a few headings
LABELS = {
    "en": {
        "lang_name": "English",
        "nav_home": "Home",
        "nav_about": "About",
        "nav_catalogue": "Catalogue",
        "nav_sellers": "Artisans",
        "nav_blog": "Stories",
        "nav_contact": "Contact",
        "nav_account": "Account",
        "tagline": "A cosy marketplace for small-time artisans",
        "cta_primary": "Explore local art",
        "cta_secondary": "Become a seller",
    },
    "kn": {
        "lang_name": "ಕನ್ನಡ",
        "nav_home": "ಮುಖಪುಟ",
        "nav_about": "ಬಗ್ಗೆ",
        "nav_catalogue": "ಸಂಗ್ರಹ",
        "nav_sellers": "ಕಲಾವಿದರು",
        "nav_blog": "ಕಥೆಗಳು",
        "nav_contact": "ಸಂಪರ್ಕ",
        "nav_account": "ಖಾತೆ",
        "tagline": "ಸಣ್ಣ ಕಲಾವಿದರಿಗಾಗಿ ಹತ್ತಿರದ ಮಾರುಕಟ್ಟೆ",
        "cta_primary": "ಸ್ಥಳೀಯ ಕಲೆಯನ್ನು ನೋಡಿ",
        "cta_secondary": "ಮಾರಾಟಗಾರರಾಗಿ ಸೇರಿ",
    },
}


def get_current_language():
    return session.get("lang", "en")


@app.context_processor
def inject_global_labels():
    lang = get_current_language()
    labels = LABELS.get(lang, LABELS["en"])
    return {
        "current_language": lang,
        "labels": labels,
        "available_languages": LABELS,
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/catalogue")
def catalogue():
    # Placeholder products – in a real app, this would come from a database
    products = [
        {
            "name": "Hand-painted terracotta pot",
            "artisan": "Lakshmi",
            "price": "₹450",
            "category": "Home & Living",
        },
        {
            "name": "Block-printed tote bag",
            "artisan": "Ravi",
            "price": "₹320",
            "category": "Accessories",
        },
        {
            "name": "Copper wire earrings",
            "artisan": "Asha",
            "price": "₹280",
            "category": "Jewellery",
        },
        {
            "name": "Miniature Mysore painting",
            "artisan": "Suresh",
            "price": "₹1,200",
            "category": "Wall Art",
        },
    ]
    categories = sorted({p["category"] for p in products})
    return render_template("catalogue.html", products=products, categories=categories)


@app.route("/sellers")
def sellers():
    # Placeholder artisans
    artisans = [
        {
            "name": "Lakshmi",
            "speciality": "Terracotta & clayware",
            "district": "Dharwad",
        },
        {
            "name": "Ravi",
            "speciality": "Hand-printed textiles",
            "district": "Dharwad",
        },
        {
            "name": "Asha",
            "speciality": "Wire jewellery",
            "district": "Dharwad",
        },
    ]
    return render_template("sellers.html", artisans=artisans)


@app.route("/blog")
def blog():
    posts = [
        {
            "title": "How SmolComp finds tiny workshops in your district",
            "excerpt": "A quick peek into how we onboard artisans who have never sold online before.",
            "author": "smolComp Team",
            "tag": "Onboarding",
        },
        {
            "title": "Pricing handmade work fairly (for both sides)",
            "excerpt": "Tips for artisans to price confidently, and for buyers to understand what goes into each piece.",
            "author": "Community Mentor",
            "tag": "Fair Trade",
        },
        {
            "title": "Why local language UI matters for artisans",
            "excerpt": "Kannada-first flows help reduce friction and build trust during checkout.",
            "author": "Product Notes",
            "tag": "Design",
        },
    ]
    return render_template("blog.html", posts=posts)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    submitted = False
    if request.method == "POST":
        # In a real app, you would send an email or store this in a database
        submitted = True
    return render_template("contact.html", submitted=submitted)


@app.route("/account", methods=["GET", "POST"])
def account():
    message = None
    if request.method == "POST":
        lang = request.form.get("language")
        if lang in LABELS:
            session["lang"] = lang
            message = "Language updated." if lang == "en" else "ಭಾಷೆ ನವೀಕರಿಸಲಾಗಿದೆ."
        else:
            message = "Unknown language choice."
    return render_template("account.html", message=message)


if __name__ == "__main__":
    app.run(debug=True)