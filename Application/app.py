from flask import Flask

app = Flask(__name__)

@app.route("/connextion")
def connextion():
    return None

@app.route("/home")
def main():
    return None

if __name__ == "__main__":
    app.run(debug=False)
