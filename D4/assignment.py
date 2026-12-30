#LEGB RULE  : Hospital management system. 

# Global scope
hospital_name = "ABC Hospital"


def department():

    # Enclosing scope
    department_name = "Cardiology"

    def patient_details():

        # Local scope
        patient_name = "Ravi"
        medical_tests = ["ECG", "Blood Test", "X-Ray"]

        print("Patient:", patient_name)

        print("Department:", department_name)

        print("Hospital:", hospital_name)

        # Built-in scope
        print("Total Tests:", len(medical_tests))

    patient_details()


department()