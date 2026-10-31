from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

DEFAULT_CARD = {
    "name": "Eager Excavator",
    "mana_cost": "{1}{R}",
    "type_line": "Creature — Human Archaeologist",
    "rules_text": (
        "Haste\n"
        "When this creature dies, create a 1/1 white Spirit creature token."
    ),
    "flavor_text": (
        "New recruits are always looking forward to their first expedition, "
        "when they should be looking for traps."
    ),
    "power": "2",
    "toughness": "1",
    "loyalty": "3",
    "frame": "red",
    "card_kind": "creature",
    "artist": "Your Name",
}


@app.route("/")
def index():
    return render_template("index.html", card=DEFAULT_CARD)


@app.route("/export", methods=["POST"])
def export_card():
    """Return the submitted card data as JSON."""
    data = request.get_json(silent=True) or {}
    return jsonify({"ok": True, "card": data})


if __name__ == "__main__":
    app.run(debug=True)