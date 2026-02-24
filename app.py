from flask import Flask, render_template, request
import csv
import os

app = Flask(__name__)

# Ensure data folder exists
if not os.path.exists("data"):
    os.makedirs("data")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=["POST"])
def register():
    name = request.form["name"]
    email = request.form["email"]
    event = request.form["event"]

    # Save data to CSV file
    with open("data/registrations.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, email, event])

    return render_template("success.html", name=name)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)