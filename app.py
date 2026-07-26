from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load("model/model.pkl")
defaults = joblib.load("model/defaults.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    sem1_enrolled = int(request.form["sem1_enrolled"])
    sem1_approved = int(request.form["sem1_approved"])
    sem1_grade = float(request.form["sem1_grade"])
    sem1_evaluations = int(request.form["sem1_evaluations"])
    sem2_enrolled = int(request.form["sem2_enrolled"])
    sem2_approved = int(request.form["sem2_approved"])
    sem2_grade = float(request.form["sem2_grade"])
    sem2_evaluations = int(request.form["sem2_evaluations"])
    tuition_up_to_date = int(request.form["tuition_up_to_date"])
    age = int(request.form["age"])

    data = pd.DataFrame([defaults])
    data["Curricular units 1st sem (enrolled)"] = sem1_enrolled
    data["Curricular units 1st sem (approved)"] = sem1_approved
    data["Curricular units 1st sem (grade)"] = sem1_grade
    data["Curricular units 1st sem (evaluations)"] = sem1_evaluations
    data["Curricular units 2nd sem (enrolled)"] = sem2_enrolled
    data["Curricular units 2nd sem (approved)"] = sem2_approved
    data["Curricular units 2nd sem (grade)"] = sem2_grade
    data["Curricular units 2nd sem (evaluations)"] = sem2_evaluations
    data["Tuition fees up to date"] = tuition_up_to_date
    data["Age at enrollment"] = age

    prediction = model.predict(data)[0]
    proba = model.predict_proba(data)[0]
    dropout_idx = list(model.classes_).index("Dropout")
    risk_score = proba[dropout_idx] * 100

    return render_template(
        "index.html",
        prediction_text=f"{prediction} ({risk_score:.1f}% dropout risk)"
    )
if __name__ == "__main__":
    app.run(debug=False)