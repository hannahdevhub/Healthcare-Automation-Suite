# A simple HealthTech automation test
patient_name = "Jane Doe"
blood_pressure = 125  # Normal is usually under 120-130

def check_vital_signs(name, bp):
    print(f"--- Running Diagnostic Test for {name} ---")
    if bp <= 130:
        print("✅ RESULT: Blood pressure is within normal range.")
    else:
        print("⚠️ ALERT: High blood pressure detected. Notify clinical lead.")

check_vital_signs(patient_name, blood_pressure)
