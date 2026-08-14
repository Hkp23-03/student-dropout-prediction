from flask import Flask, render_template, request
import joblib
import pandas as pd
from database import init_db, save_prediction, get_all_predictions, count_predictions

app = Flask(__name__)
init_db()

model = joblib.load("model/model.pkl")
defaults = joblib.load("model/defaults.pkl")


def generate_suggestions(data, risk_score):
    suggestions = []
    if data["tuition_up_to_date"] == 0:
        suggestions.append("Connect the student with the financial aid office — unpaid tuition is one of the strongest dropout predictors.")
    if data["sem1_enrolled"] > 0 and data["sem1_approved"] / data["sem1_enrolled"] < 0.5:
        suggestions.append("Flag for academic advising — fewer than half of first semester units were approved.")
    if data["sem2_enrolled"] > 0 and data["sem2_approved"] / data["sem2_enrolled"] < 0.5:
        suggestions.append("Schedule a check-in — second semester approval rate is low.")
    if data["sem2_grade"] < data["sem1_grade"]:
        suggestions.append("Grades declined between semesters — consider a tutoring referral before next term.")
    if not suggestions:
        suggestions.append("No major red flags — continue routine monitoring.")
    return suggestions


@app.route("/")
def dashboard():
    return render_template("dashboard.html", active="dashboard", total_predictions=count_predictions())


@app.route("/predict", methods=["GET", "POST"])
def predict():
    if request.method == "GET":
        return render_template("predict.html", active="predict")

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

    row = pd.DataFrame([defaults])
    row["Curricular units 1st sem (enrolled)"] = sem1_enrolled
    row["Curricular units 1st sem (approved)"] = sem1_approved
    row["Curricular units 1st sem (grade)"] = sem1_grade
    row["Curricular units 1st sem (evaluations)"] = sem1_evaluations
    row["Curricular units 2nd sem (enrolled)"] = sem2_enrolled
    row["Curricular units 2nd sem (approved)"] = sem2_approved
    row["Curricular units 2nd sem (grade)"] = sem2_grade
    row["Curricular units 2nd sem (evaluations)"] = sem2_evaluations
    row["Tuition fees up to date"] = tuition_up_to_date
    row["Age at enrollment"] = age

    prediction = model.predict(row)[0]
    proba = model.predict_proba(row)[0]
    dropout_idx = list(model.classes_).index("Dropout")
    risk_score = proba[dropout_idx] * 100

    form_data = {
        "sem1_enrolled": sem1_enrolled, "sem1_approved": sem1_approved,
        "sem1_grade": sem1_grade, "sem1_evaluations": sem1_evaluations,
        "sem2_enrolled": sem2_enrolled, "sem2_approved": sem2_approved,
        "sem2_grade": sem2_grade, "sem2_evaluations": sem2_evaluations,
        "tuition_up_to_date": tuition_up_to_date, "age": age,
    }
    save_prediction(form_data, prediction, risk_score)
    suggestions = generate_suggestions(form_data, risk_score)

    return render_template(
        "predict.html",
        active="predict",
        prediction=prediction,
        prediction_text=f"{prediction} ({risk_score:.1f}% dropout risk)",
        suggestions=suggestions
    )


@app.route("/history")
def history():
    records = get_all_predictions()
    return render_template("history.html", active="history", records=records)


if __name__ == "__main__":
    app.run(debug=False)