from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_URL = "https://api.dictionaryapi.dev/api/v2/entries/en/"

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    error = None
    word = None

    if request.method == "POST":
        word = request.form.get("word")
        response = requests.get(API_URL + word)

        if response.status_code == 200:
            data = response.json()

            for meaning in data[0]["meanings"]:
                part_of_speech = meaning["partOfSpeech"]
                definitions = meaning["definitions"]

                for definition in definitions:
                    results.append({
                        "part_of_speech": part_of_speech,
                        "definition": definition["definition"]
                    })
        else:
            error = "Word not found. Please try another word."

    return render_template(
        "index.html",
        word=word,
        results=results,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
