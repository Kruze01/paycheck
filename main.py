"""
------------- Main Features ----------------
- create or modify event
- create or modify employee
- create or modify poll => set deadline, total count, waiting list... when deadline sets, auto-creates Attendance and Payment records for all registered people
- take attendance for event
- track or make payment for employees (filter by event, employee, payment_status)
- check event list and event details
- check employee list and profiles
- activity log
"""

from app_features import *

def welcome():
    welcome_message = "\n===== Welcome to Our System =====" \
    "\n\n" \
    "1. Events\n" \
    "2. Employees\n" \
    "3. Event Polls\n" \
    "4. Employee Attendance\n" \
    "5. Payments\n" \
    "6. Activity History" \
    "\n\n" 
    print(welcome_message)

def events():
    view_event_details()
    create_event()
    modify_event()
    remove_event()
    find_events()
    list_events()

def employees():
    view_employee_profile()
    create_employee()
    modify_employee()
    remove_employee()
    find_employees()
    list_employees()

def event_polls():
    view_event_poll()
    create_poll()
    modify_poll()
    remove_poll()
    modify_votes_for_poll()
    find_polls()
    list_polls()

def employee_attendance():
    modify_attendance_for_event()
    list_attendance_for_event()

def payments():
    list_completed_payments()
    list_pending_payments()
    make_payment()

def activity_history():
    list_activity_history()

def main():
    while True:
        welcome()
        user_input = int(input("Enter a number from Menu: "))
        match user_input:
            case 1:
                events()
            case 2:
                employees()
            case 3:
                event_polls()
            case 4:
                employee_attendance()
            case 5:
                payments()
            case 6:
                activity_history()
            case -1:
                print("\n===== Exited =====")
                return
            case _: 
                print("\n*** Note: Please enter the available numbers from the Menu. ***")

main()

