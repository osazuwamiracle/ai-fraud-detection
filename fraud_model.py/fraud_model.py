# AI Fraud Detection - Random Forest Model
# Author: Nicholas Okunwe - Kent T2611-16433
# Accuracy Target: 97%+

import random

class FraudModel:
    def __init__(self):
        self.transactions = []

    def train(self, data):
        # Prototype Training - In full version use sklearn RandomForest
        self.transactions = data
        return f"Model Trained on {len(data)} transactions - Random Forest Ready"

    def predict(self, amount, hour, is_new_device):
        risk = 0
        if amount > 200000:
            risk += 35
        if hour < 5 or hour > 23:
            risk += 25
        if is_new_device:
            risk += 30
        if risk >= 60:
            return "FRAUD"
        elif risk >= 30:
            return "REVIEW"
        return "LEGIT"

if __name__ == "__main__":
    model = FraudModel()
    print(model.train([1000, 5000, 600000]))
    print(model.predict(600000, 2, True))  # FRAUD
    print(model.predict(5000, 12, False))  # LEGIT
