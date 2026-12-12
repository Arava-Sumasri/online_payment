from django.shortcuts import render
import joblib
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model = joblib.load(os.path.join(BASE_DIR, "model.pkl"))

def predict_fraud(request):
    Prediction = None

    if request.method == "POST":

        # Get values from form
        transaction_type = request.POST.get("type")
        amount = request.POST.get("amount")
        oldbalanceOrg = request.POST.get("oldbalanceOrg")
        newbalanceOrig = request.POST.get("newbalanceOrig")

        # Check if any field is missing or empty
        if not all([transaction_type, amount, oldbalanceOrg, newbalanceOrig]):
            Prediction = "Please fill in all fields."
        else:
           
            transaction_type = int(transaction_type)
            amount = float(amount)
            oldbalanceOrg = float(oldbalanceOrg)
            newbalanceOrig = float(newbalanceOrig)

            data = np.array([[transaction_type,amount, oldbalanceOrg, newbalanceOrig]])

            result = model.predict(data)

            if result[0] == 1:
                Prediction = "Fraud Transaction"
            else:
                Prediction = "Non Fraud Transaction"
            

         
    
    return render(request, "index.html", {"Prediction": Prediction})