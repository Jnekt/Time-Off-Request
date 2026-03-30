from flask import Flask, request, jsonify
import json 
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def load_users(file_name = "database.json"):
    '''function: load users 
        purpose: read username and password from database.txt
        input: database file
        output: dictionary {username: password} '''
    
    #open file in read mode:
    with open(file_name, "r") as f:
        return json.load(f)
    
#expects username and password from client, replies with "login successful" or "invalid login"
@app.route("/login", methods = ['POST'])
def validated_credentials():
    '''function: validated credentials 
        purpose: compare given login data with stored credentials
        input: credentials file (json file)
        output: dictionary, status, and message '''
    users = load_users()
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    #data validation:
    
    if username in users and users[username] == password:
            return jsonify({"Status": "Success", "Message": "Login Successful"}), 200
    elif username in users:
            return jsonify({"Status": "Failed", "Message": "Incorrect Password"}), 401
    else:
        return jsonify({"Status": "Failed", "Message": "Username Not Found"}), 404

if __name__ == "__main__":
     app.run(debug=True, port = 5000)
