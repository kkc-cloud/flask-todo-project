from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Flask App Running"

@app.route('/api')
def api():
    return jsonify({
        "name": "Krishnkant",
        "role": "DevOps Engineer",
        "status": "Learning Kubernetes"
    })

@app.route('/todo')
def todo():
    return render_template("index.html")

@app.route('/submittodoitem', methods=['POST'])
def submit():
    data = {
        "itemName": request.form.get("itemName"),
        "itemDescription": request.form.get("itemDescription")
    }
    return f"Received: {data}"

if __name__ == '__main__':
    app.run(debug=True)
