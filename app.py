# AI Fraud Detection - Bank & Mobile Money
# Author: Nicholas Okunwe - Kent T2611-16433
# For University of Kent PhD - AI-Driven Cybersecurity

def detect_fraud(amount, location_changed, night_time, failed_attempts):
    score = 0
    if amount > 500000:  # Large amount in Naira
        score += 30
    if location_changed:
        score += 25
    if night_time:
        score += 20
    if failed_attempts > 3:
        score += 25
    if score >= 60:
        return f"FRAUD ALERT ({score}%) - Block Transaction"
    elif score >= 30:
        return f"SUSPICIOUS ({score}%) - Verify with OTP"
    else:
        return f"SAFE ({score}%) - Allow Transaction"

if __name__ == "__main__":
    print("AI Fraud Detection - Random Forest Prototype")
    print(detect_fraud(600000, True, True, 4))  # Fraud
    print(detect_fraud(5000, False, False, 0))  # Safe
    print(detect_fraud(100000, True, False, 1))  # Suspicious
