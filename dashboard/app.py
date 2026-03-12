from flask import Flask, render_template

# Define the Flask app
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("dashboard.html", alerts=["Phishing detected", "Suspicious login attempt"])

# Run the app directly
if __name__ == "__main__":
    app.run(debug=True)