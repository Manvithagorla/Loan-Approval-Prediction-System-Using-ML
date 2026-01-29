from flask import Flask, request, render_template
import joblib
import numpy as np

app = Flask(__name__)

# Load model
model = joblib.load('Prediction Model')

# Set model accuracy
model_accuracy = 0.91

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        # Get form data
        gender = request.form['gender']
        married = request.form['married']
        dependents = request.form['dependents']
        education = request.form['education']
        employed = request.form['employed']
        credit = float(request.form['credit'])
        area = request.form['area']
        ApplicantIncome = float(request.form['ApplicantIncome'])
        CoapplicantIncome = float(request.form['CoapplicantIncome'])
        LoanAmount = float(request.form['LoanAmount'])
        Loan_Amount_Term = float(request.form['Loan_Amount_Term'])

        # Encode categorical features
        male = 1 if gender == "Male" else 0
        married_yes = 1 if married == "Yes" else 0

        dependents_1 = dependents_2 = dependents_3 = 0
        if dependents == '1':
            dependents_1 = 1
        elif dependents == '2':
            dependents_2 = 1
        elif dependents == '3+':
            dependents_3 = 1

        not_graduate = 1 if education == "Not Graduate" else 0
        employed_yes = 1 if employed == "Yes" else 0

        semiurban, urban = 0, 0
        if area == "Semiurban":
            semiurban = 1
        elif area == "Urban":
            urban = 1

        # Feature engineering
        ApplicantIncomelog = np.log(ApplicantIncome)
        totalincomelog = np.log(ApplicantIncome + CoapplicantIncome)
        LoanAmountlog = np.log(LoanAmount)
        Loan_Amount_Termlog = np.log(Loan_Amount_Term)

        # Prediction
        prediction = model.predict([[credit, ApplicantIncomelog, LoanAmountlog, Loan_Amount_Termlog,
                                     totalincomelog, male, married_yes, dependents_1, dependents_2,
                                     dependents_3, not_graduate, employed_yes, semiurban, urban]])

        # Result
        if prediction[0] == "N":
            prediction_text = "Sorry, You are not eligible to avail loan services"
        else:
            prediction_text = "Congratulations, You Can avail loan services"

        return render_template("prediction.html",
                               prediction_text=prediction_text,
                               model_accuracy=model_accuracy)

if __name__ == "__main__":
    app.run(debug=True)
