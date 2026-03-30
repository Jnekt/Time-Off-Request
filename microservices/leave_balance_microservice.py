from flask import Flask, jsonify
import json

app = Flask(__name__)


def load_balances():
    try:
        with open('leave_balance.json', 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

@app.route('/leave_balance/<username>', methods=['GET'])

def get_leave_balance(username):
    balances = load_balances()
    user_balance = balances.get(username)
    print(f'Your username is: {username}')
    if user_balance:
        return jsonify(user_balance['LeaveBalance']), 200
    else:
        return jsonify({'Message': 'User not found'}), 404

if __name__ == '__main__':
    app.run(debug=True, port=6000)