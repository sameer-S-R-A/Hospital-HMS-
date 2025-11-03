# print('=======================================')
# print('Appointment booking[HMS]')
# print('=======================================')
# a = str(input('Patient Name:-'))
# b = int(input('Phone No.:-'))
#
# print('=======================================')
# print('🌟Patient Registration🌟')
# print('=======================================')
# print(f'Patient Name:- {a}\n Phone No.:- {b}')
# print('{BOOK APPOINTMENT=[1]}\n{MY APPOINTMENT=[2]}')
# while True:
#     choice = input('Select:- ')
#
#     if choice == '1':
#         # Book Appointment
#         print("Booking appointment...")
#         break
#     elif choice == '2':
#         # My Appointment
#         print("Viewing appointments...")
#         break
#     else:
#         print('Invalid selection! Please try again.')
#         # Loop continues, asking for input again
from datetime import datetime

# 🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟
# ==================== HOSPITAL MANAGEMENT SYSTEM ====================
# This program allows patients to book and view appointments with doctors

# Display welcome header
print('=' * 50)
print('Appointment booking[HMS]')
print('=' * 50)

# ==================== PATIENT REGISTRATION ====================
# Take patient details as input
# str() ensures name is stored as string
a = str(input('Patient Name:- '))

# int() converts phone number input to integer
b = int(input('Phone No.:- '))

# Display patient registration confirmation
print('=' * 50)
print('⭐ Patient Registration⭐ ')
print('=' * 50)

# f-string formatting to display patient details
print(f'Patient Name:- {a}\n Phone No.:- {b}')

# Show main menu options
print('{BOOK APPOINTMENT=[1]}\n{MY APPOINTMENT=[2]}')

# ==================== DATA STRUCTURE ====================
# Dictionary to store all appointments
# Key: Patient name, Value: Nested dictionary with appointment details
appointments = {}

# ==================== MAIN PROGRAM LOOP ====================
# while True creates an infinite loop that runs until 'break' is called
while True:
    # Get user's menu choice
    choice = input('Select:- ')

    # ==================== OPTION 1: BOOK APPOINTMENT ====================
    # Check if user wants to book an appointment
    if choice == '1':
        # Display booking section header
        print("\n" + "=" * 50)
        print("📅 Booking Appointment")
        print("=" * 50)

        # ==================== DOCTOR SELECTION ====================
        # Show list of available doctors
        print("\nSelect Doctor:")
        print("1. Dr. Ram")
        print("2. Dr. Sita")
        print("3. Dr. Jain")

        # Get doctor selection from user
        doc_choice = input("\nEnter doctor number (1-3):- ")

        # Dictionary mapping doctor numbers to doctor names
        # Key-value pairs for easy lookup
        doctors = {
            '1': 'Dr. Ram',
            '2': 'Dr. Sita',
            '3': 'Dr. Jain'
            '4': 'Dr. '
        }

        # ==================== VALIDATE DOCTOR SELECTION ====================
        # 'in' operator checks if doc_choice exists as a key in doctors dictionary
        if doc_choice in doctors:
            # Retrieve doctor name using dictionary key
            doctor_name = doctors[doc_choice]

            # ==================== GET APPOINTMENT DETAILS ====================
            # Input appointment date
            date = input(f"Enter appointment date (DD/MM/YYYY):- ")

            # Input appointment time
            time = input(f"Enter appointment time (HH:MM):- ")

            # ==================== STORE APPOINTMENT ====================
            # Store appointment in nested dictionary structure
            # Patient name (a) is the key, appointment details are the value
            appointments[a] = {
                'doctor': doctor_name,
                'date': date,
                'time': time,
                'phone': b
            }

            # ==================== CONFIRMATION MESSAGE ====================
            # Display success message with appointment details
            print("🌟" * 50)
            print("\n✅ Appointment booked successfully!")
            print(f'Patient Name:- {a}\n Phone No.:- {b}')
            print(f"Doctor: {doctor_name}")
            print(f"Date: {date}")
            print(f"Time: {time}")
            print("=" * 50)
        else:
            # Invalid doctor selection error message
            print("Invalid doctor selection!")

        # Break exits the while loop after booking
        break

    # ==================== OPTION 2: VIEW APPOINTMENT ====================
    # Check if user wants to view their appointment
    elif choice == '2':
        # Display appointments section header
        print("\n" + "=" * 50)
        print("📋 My Appointments")
        print("=" * 50)

        # ==================== CHECK IF APPOINTMENT EXISTS ====================
        # 'in' operator checks if patient name exists in appointments dictionary
        if a in appointments:
            # Retrieve appointment details for this patient
            appt = appointments[a]

            # Display all appointment information
            print(f"\nPatient Name: {a}")
            print(f"Phone No.: {b}")
            # Access nested dictionary values using keys
            print(f"Doctor: {appt['doctor']}")
            print(f"Date: {appt['date']}")
            print(f"Time: {appt['time']}")
            print("=" * 50)
        else:
            # No appointment found - display error message
            print("\n❌ No appointments found!")
            print("Please book an appointment first.")
            print("=" * 50)

        # Break exits the while loop after viewing
        break

    # ==================== INVALID SELECTION ====================
    else:
        # Handle invalid menu choice
        print('Invalid selection! Please try again.')
        # Loop continues without break, asking for input again

# ==================== PROGRAM EXIT ====================
# Thank you message displayed when program ends
print("\n✨ Thank you for using HMS! ✨")

