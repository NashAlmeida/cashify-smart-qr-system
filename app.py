from flask import Flask, render_template, request
import json

app = Flask(__name__)

with open("phones.json") as f:
    phones = json.load(f)

@app.route("/")
def home():

    code = request.args.get("code")
    phone = None

    if code:
        phone = phones.get(code.upper())

    return render_template(
        "index.html",
        phone=phone,
        code=code
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
