from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

print("Starting Flask Server...")

# load model
model = pickle.load(open("credit_model.pkl","rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    income = float(request.form["income"])
    debt = float(request.form["debt"])
    payment = float(request.form["payment"])
    age = float(request.form["age"])

    data = np.array([[income, debt, payment, age]])

    prediction = model.predict(data)

    if prediction[0] == 1:
        result = "Good Credit Score"
    else:
        result = "Bad Credit Score"

    return jsonify({"result": result})


if __name__ == "__main__":
    print("Server Running...")
    app.run(host="127.0.0.1", port=5000, debug=True)