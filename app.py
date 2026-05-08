from flask import Flask, render_template, request
import pickle
import mysql.connector

app = Flask(__name__)

# model load
model = pickle.load(open("model.pkl", "rb"))

# mysql connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="pizza_db"
)

cursor = db.cursor()

@app.route('/')
def home():
    return render_template("index.html")


@app.route('/predict', methods=['POST'])
def predict():

    name = request.form['name']
    contact = request.form['contact']

    inch = int(request.form['inch'])
    toppings = int(request.form['toppings'])
    distance_km = int(request.form['distance'])

    inp = [[inch, toppings, distance_km]]

    prediction = model.predict(inp)[0]

    # save in database
    sql = """
    INSERT INTO orders
    (name, contact, inch, toppings, distance_km, prediction)
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    values = (
        name,
        contact,
        inch,
        toppings,
        distance_km,
        float(prediction)
    )

    cursor.execute(sql, values)
    db.commit()

    return render_template(
        "index.html",
        prediction_text=f"Predicted Price = {prediction}"
    )


if __name__ == "__main__":
    app.run(debug=True)