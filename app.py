from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# sample projects data (you can replace with your own)
projects = [
    {"title": "Job Scraper", "desc": "Python + Selenium job scraping, CSV output", "link": "#"},
    {"title": "To-Do CLI", "desc": "Persistent to-do list with file storage", "link": "#"},
    {"title": "Sales Analysis", "desc": "Pandas analysis + charts", "link": "#"}
]

@app.route("/")
def home():
    return render_template("index.html", projects=projects)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")
        # For internship demo: we just show a thank you page.
        # (In production you'd save/send the message.)
        return render_template("contact.html", sent=True, name=name)
    return render_template("contact.html", sent=False)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
