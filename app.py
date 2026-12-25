from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/features")
def features():
    return render_template("features.html")

@app.route("/download")
def download():
    return render_template("download.html")

@app.route("/install")
def install():
    return render_template("install.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.errorhandler(404)
def not_found(error):
    return "Page not found", 404


if __name__ == "__main__":
    app.run(debug=True)