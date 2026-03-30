from flask import Flask, jsonify, request
import random
import time

app = Flask(__name__)

one_time_passwords = {}

def generate_otp():
    """Generate 6-digit one-time password."""
    return str(random.randint(100000, 999999))

@app.route('/send_otp', methods=['POST'])
def send_otp():
    """Generate and send OTP to user."""
    data = request.get_json()
    username = data.get('username')

    if not username:
        return jsonify({'Status':'Failed', 'Message': 'Username required'}), 400

    otp = generate_otp()
    one_time_passwords[username] = {'otp': otp, 'timestamp': time.time()}

    
    print(f'OTP for {username}: {otp}')

    return jsonify({'Status': 'Success', 'Message': f'OTP sent to user {username}'}), 200

@app.route('/verify_otp', methods=['POST'])
def verify_otp():
    """Verify the provided OTP."""
    data = request.get_json()
    username = data.get('username')
    otp = data.get('otp')

    if username not in one_time_passwords:
        return jsonify({'Status':'Failed', 'Message': 'OTP Not Found'}), 404

    stored = one_time_passwords[username]

    if time.time() - stored['timestamp'] > 300:
        return jsonify({'Status':'Failed', 'Message': 'OTP expired'}), 401

    if otp == stored['otp']:
        del one_time_passwords[username]
        return jsonify({'Status':'Success', 'Message': 'OTP verified successfully'}), 200
    else:
        return jsonify({'Status':'Failed', 'Message': 'Invalid OTP'}), 401
    
if __name__ == '__main__':
    app.run(debug=True, port=7000)