#Hospital patient record backup

import copy

patient = {
    "name": "Ravi",
    "medical_tests": ["Blood Test", "X-Ray"],
    "billing": {
        "consultation": 500,
        "tests": 1500
    }
}

# Create independent backup
patient_backup = copy.deepcopy(patient)

# Update current patient record
patient["medical_tests"].append("ECG")

patient["billing"]["tests"] = 2500

print("Updated Patient:", patient)

print("Original Backup:", patient_backup)

print("Same Patient Dictionary:",
      patient is patient_backup)

print("Same Medical Tests:",
      patient["medical_tests"] is patient_backup["medical_tests"])

print("Same Billing Dictionary:",
      patient["billing"] is patient_backup["billing"])


