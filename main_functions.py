import time
import json
import os
import requests
from datetime import datetime

def get_json_file_path():
    """
    Returns the absolute path to the 'requests.json' file in the same directory as this script.
    This function ensures that the JSON file is created and accessed in the correct location, regardless of where the script is run from.
    """
    current_dir = os.path.dirname(os.path.abspath(__file__))
    json_file_path = os.path.join(current_dir, 'requests.json')
    return json_file_path

def submit_request():
    """
    Prompts the user to enter the start and end dates for a time-off request.
    """
    print('\nSubmit a Time-Off Request')
    print('-------------------------')

    while True: 
        start_date_str = input('[Enter the start date for your time-off request (YYYY-MM-DD)]: ')
        try:
            start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
        except ValueError:
            print('\nInvalid date format. Please enter the date in YYYY-MM-DD format.')
            continue
        end_date_str = input('[Enter the end date for your time-off request (YYYY-MM-DD)]: ')
        try:
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d')
        except ValueError:
            print('\nInvalid date format. Please enter the date in YYYY-MM-DD format.')
            continue
        if end_date < start_date:
            print('\nEnd date cannot be before start date. Please enter valid dates.')
            continue
        if start_date < datetime.now():
            print('\nStart date cannot be in the past. Please enter a future date.')
            continue
        if confirm_request(start_date, end_date):
            break

    print('\nNote: Submitting a request does not guarantee approval. Your manager or HR may deny it based on availability or company policies.')
    return_to_main_menu()

def confirm_request(start_date, end_date):
    """
    Confirms the time-off request with the user.
    Prompts the user to confirm or edit the dates entered for the time-off request.
    """
    print(f'\nYou entered: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}.')
    while True:
        choice = input('\nType -confirm to confirm your request or -edit to change your dates: ')
        if choice == '-confirm':
            request = {
                'employee_id': '789',
                'start_date': start_date.strftime('%Y-%m-%d'),
                'end_date': end_date.strftime('%Y-%m-%d'),
                'status': 'Pending'
            }
            save_request(request)
            print('\nYour time-off request has been submitted for approval.')
            return True
        elif choice == '-edit':
            return False
        else:
            print('\nInvalid input. Please type -confirm to confirm your request or -edit to change your dates.')

def save_request(request):
    """
    Saves the time-off request to a JSON file.
    This function is called after the user confirms their time-off request.
    """
    try:
        with open(get_json_file_path(), 'r') as file:
            requests = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        requests = []
    requests.append(request)
    with open(get_json_file_path(), 'w') as file:
        json.dump(requests, file, indent=4)


def check_status():
    """
    Prints the status of the user's time-off requests.
    """
    print('\n Your Time-Off Requests')
    print('-------------------------')
    try:
        with open(get_json_file_path(), 'r') as file:
            requests = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print('\nNo time-off requests found. Please submit a request first.')
    for index, req in enumerate(requests, start=1):
        print(f'{index}. Start Date: {req['start_date']}\n   End Date:   {req['end_date']} \n   Status:     {req['status']}\n')
    print('\nNote: Denied requests cannot be edited or resubmitted through this system. ' \
          '\nPlease contact HR if you need to appeal a request.')
    return_to_main_menu()

def check_leave_balance(current_user):
    """
    Calls the Leave Balance microservice and prints the user's leave balance.
    """
    try:
        # Call the microservice endpoint
        response = requests.get(f'http://127.0.0.1:6000/leave_balance/{current_user}')
        
        if response.status_code == 200:
            balance_data = response.json()
            sick_time = balance_data.get('SickTime', 0)
            vacation_time = balance_data.get('VacationTime', 0)
            
            print('\nYour Leave Balance:')
            print("-------------------")
            print(f'  Sick Time: {sick_time} days')
            print(f'  Vacation Time: {vacation_time} days')
        else:
            print(f"\nError: {response.json().get('Message', 'Unable to retrieve balance.')}")
    
    except requests.exceptions.RequestException as e:
        print(f'\nAn error occurred while contacting the Leave Balance service: {e}')
    
    return_to_main_menu()

def show_help():
    """
    Prints the help information for the Time-Off Request System. 
    This function is called when the user selects the help option from the main menu.
    """
    print(
        '\nHelp Menu - Time-Off Request System\n' \
        '\n1 - Submit a time-off request:'
         '\n        Prompts for start and end dates.'
         '\n        Requests are subject to approval and may be denied.'
         '\n        You\'ll receive a status update once processed.\n' \
        '\n2 - Check status of your requests:' 
         '\n        Displays Pending, Approved, or Denied requests.'
         '\n        Denied requests cannot be modified here. Please contact HR for more info.\n' \
         '\n3 - Check your leave balance:' 
         '\n        Displays Sick Time and Vacation Time available.'
         '\n4 - View company holidays:'
         '\n        Displays a list of upcoming company holidays.'
        '\n0 - Logs you out of the system and exits the program.')
    return_to_main_menu()
    
def return_to_main_menu():
    """
    Prompts the user to return to the main menu after completing an action.
    """
    choice = input('\n[Press Enter to return to Main Menu]')
    if choice == '':
        print('\nReturning to Main Menu...')
        time.sleep(1)
        return
    
def check_holidays():
    """
    Call the Holiday microservice and prints holidays.
    """
    try:
        response = requests.get("http://127.0.0.1:8000/holidays")
        if response.status_code == 200:
            data = response.json()
            print("\nCompany Holidays:")
            print("-----------------")
            for holiday in data["Holidays"]:
                print(f"{holiday['date']} - {holiday['name']}")
        else:
            print("\nError retrieving holidays.")
    except requests.exceptions.RequestException as e:
        print(f"\nAn error occurred while contacting the Holiday Calendar service: {e}")
    return_to_main_menu()
