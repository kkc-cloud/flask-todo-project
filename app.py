from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Flask App Running"

@app.route('/api')
def api():
    return jsonify({"message": "Hello from API"})

if __name__ == '__main__':
    app.run(debug=True)
