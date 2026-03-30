import getpass
import requests
from main_functions import submit_request, check_status, show_help, check_leave_balance, check_holidays

def login():
    """
    Handles user login by prompting for Employee ID and Password.
    """
    employee_id = input('[Enter Employee ID]: ')
    password = getpass.getpass('[Enter Password]: ')

    login_credentials = {
        'username': employee_id,
        'password': password
    }

    try:
        login_response = requests.post('http://127.0.0.1:5000/login', json=login_credentials)
        try:
            data = login_response.json()
        except ValueError:
            print('\nError: Received invalid response from server.')
            return None
        print(f"\n{data.get('Message', 'Unexpected response from server.')}")
        if login_response.status_code == 200:
            try:
                otp_response = requests.post('http://127.0.0.1:7000/send_otp', json={'username': employee_id})
                if otp_response.status_code == 200:
                    otp = input('\n[Enter your OTP]: ')
                    verify_response = requests.post('http://127.0.0.1:7000/verify_otp', json={'username': employee_id, 'otp': otp})
                    verify_data = verify_response.json()
                    print(f"\n{verify_data.get('Message', 'Unexpected response from server.')}")
                    if verify_response.status_code == 200:
                        return employee_id
                    else:
                        return None
                else:
                    print(f"\nError: {otp_response.json().get('Message', 'Unable to send OTP.')}")
                    return None
            
            except requests.exceptions.RequestException as e:
                print(f'\nAn error occurred while sending OTP: {e}')
                return None

    except requests.exceptions.RequestException as e:
        print(f'\nAn error occurred while trying to log in: {e}')
        return None


def main_menu(current_user):
        """
        Displays the main menu for the Time-Off Request System.
        This function is called after a successful login and allows the user to navigate through the system's features, 
        such as submitting a time-off request, checking the status of existing requests, and viewing help.
        """
        while True:
            print(
                f'\nWelcome to the Main Menu, {current_user}!\n'
                '\n This System helps you efficiently manage your time-off requests.\n'
                '\n What would you like to do today?\n'
                '\n     1 - Submit a new time-off request'
                '\n     2 - Check the status of an existing request'
                '\n     3 - Check your leave balance'
                '\n     4 - View company holidays'
                '\n     5 or -help - View help information'
                '\n     0 - Logout')
            choice = input('\n[Enter a key]: ')
            if choice == '1':
                submit_request()
            elif choice == '2':
                check_status()
            elif choice == '3':
                check_leave_balance(current_user)
            elif choice == '4':
                check_holidays()
            elif choice in ['5', '-help']:
                show_help()
            elif choice == '0':
                print('\nLogging out. Thank you for using the Time-Off Request System.')
                break
            else:
                print('\nInvalid choice. Please restart the program and select a valid option.')

print('Welcome to the Time-Off Request System\n')
print('Please log in to continue\n')

user = login()
if user:
    main_menu(user)