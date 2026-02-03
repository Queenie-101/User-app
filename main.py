from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

entries = []

# ENTRY PAGE (FORM)
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        item_count = int(request.form["item_count"])

        entries.append({
            "name": name,
            "email": email,
            "item_count": item_count
        })

        # After submit → go to results page
        return redirect(url_for("results"))

    return render_template("index.html")


# RESULTS PAGE
@app.route("/results")
def results():
    total_entries = len(entries)

    if total_entries == 0:
        winner = {"name": "N/A", "email": "N/A", "item_count": 0}
    else:
        winner = max(entries, key=lambda e: e["item_count"])

    return render_template(
        "dashboard.html",
        total_entries=total_entries,
        winner=winner
    )


if __name__ == "__main__":
    app.run(debug=True)
