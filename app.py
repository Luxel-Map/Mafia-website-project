from flask import Flask, render_template

app = Flask(__name__)

DISCORD_URL = "https://discord.gg/mafias"

items = [
    {
        "id": 1,
        "name": "Example Item 1",
        "slug": "example-item-1",
        "image": "",
        "rarity": "Common",
        "stability": "Stable",
        "type": "Item",
        "value": 100,
        "updated_at": "2026-10-01",
        "demand": "High",
        "supply": "Medium",
        "circulation": 0,
        "chart_points": [
        {"date": "2026-09-14", "value": 100},
        {"date": "2026-09-20", "value": 120},
        {"date": "2026-09-26", "value": 95},
        {"date": "2026-10-02", "value": 140},
        {"date": "2026-10-08", "value": 130},
        {"date": "2026-10-14", "value": 160},
        ],
    },
    {
        "id": 2,
        "name": "Example Item 2",
        "slug": "example-item-2",
        "image": "",
        "rarity": "Epic",
        "stability": "Stable",
        "type": "Item",
        "value": 300,
        "updated_at": "2026-10-01",
        "demand": "High",
        "supply": "Medium",
        "circulation": 0,
    }
]


@app.template_filter("number")
def number(value):
    return f"{value:,}"


@app.route("/")
def values():
    stabilities = sorted({item["stability"] for item in items})
    rarities = sorted({item["rarity"] for item in items})
    types = sorted({item["type"] for item in items})

    return render_template(
        "values.html",
        items=items,
        stabilities=stabilities,
        rarities=rarities,
        types=types,
        discord_url=DISCORD_URL,
    )

@app.route("/item/<slug>")
def item(slug):
    selected_item = next(
        (i for i in items if i["slug"] == slug),
        None
    )

    if selected_item is None:
        return "Item not found", 404

    return render_template(
        "item.html",
        item=selected_item,
        chart_points=selected_item.get("chart_points", []),
        discord_url=DISCORD_URL,
    )

@app.route("/trade-calculator")
def trade_calculator():
    return render_template(
        "trade_calculator.html",
        items=items,
        discord_url=DISCORD_URL,
    )

@app.route("/login")
def login():
        return render_template(
                "login.html",
                discord_url=DISCORD_URL,
            )


@app.route("/logout")
def logout():
    return "Logged out"


@app.route("/change-password")
def change_password():
    return "Change Password"


@app.route("/admin")
def admin():
    return "Admin"


@app.route("/root-admin")
def root_admin():
    return "Root Admin"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)