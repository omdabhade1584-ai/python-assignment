# Q2. Hospital Patient Management System (Moderate – 7 Marks)
# Create a Python program to manage patient registration and consultation using
# multithreading.
# 1. Create a class named Patient with:
# o Patient ID
# o Patient Name
# o Disease Name
# 2. Create two threads:
# o Registration Thread
# o Consultation Thread
# 3. The Registration Thread should display patient details.
# 4. The Consultation Thread should display consultation status.
# 5. Handle the following exceptions:
# o Patient ID should be numeric.
# o Patient Name should not be empty.
# o Disease Name should not be empty.

import threading


class Patient:
    """Class to store patient details with validation."""

    def __init__(self, patient_id, patient_name, disease_name):
        # Validate Patient ID is numeric
        if not str(patient_id).isdigit():
            raise ValueError("Patient ID should be numeric.")
        # Validate Patient Name is not empty
        if not patient_name or not patient_name.strip():
            raise ValueError("Patient Name should not be empty.")
        # Validate Disease Name is not empty
        if not disease_name or not disease_name.strip():
            raise ValueError("Disease Name should not be empty.")

        self.patient_id = int(patient_id)
        self.patient_name = patient_name.strip()
        self.disease_name = disease_name.strip()


def registration_thread(patient):
    """Thread 1: Displays patient registration details."""
    print("\n[Registration Thread] Patient registered successfully.")
    print(f"  Patient ID   : {patient.patient_id}")
    print(f"  Patient Name : {patient.patient_name}")
    print(f"  Disease Name : {patient.disease_name}")


def consultation_thread(patient):
    """Thread 2: Displays consultation status."""
    print("\n[Consultation Thread] Consultation status:")
    print(f"  Patient {patient.patient_name} (ID: {patient.patient_id}) "
          f"is being consulted for {patient.disease_name}.")
    print("  Status: Consultation in progress...")


def main():
    try:
        patient_id = input("Enter Patient ID: ").strip()
        patient_name = input("Enter Patient Name: ").strip()
        disease_name = input("Enter Disease Name: ").strip()

        # Create Patient object (validation happens in constructor)
        patient = Patient(patient_id, patient_name, disease_name)

        # Create and start two threads
        t1 = threading.Thread(target=registration_thread, args=(patient,))
        t2 = threading.Thread(target=consultation_thread, args=(patient,))

        t1.start()
        t2.start()

        # Wait for both threads to complete
        t1.join()
        t2.join()

        print("\nAll threads completed.")

    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()