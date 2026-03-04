from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route("/")
def home():
    try:
        df = pd.read_csv("results.csv")

        availability = round((df["success"].sum() / len(df)) * 100, 2)
        avg_response = round(df["response_time"].mean(), 3)

        table = df.tail(20).to_html(classes="table table-striped", index=False)

    except:
        availability = 0
        avg_response = 0
        table = "Aucun résultat disponible"

    return render_template("index.html",
                           table=table,
                           availability=availability,
                           avg_response=avg_response)

if __name__ == "__main__":
    app.run(debug=True)
