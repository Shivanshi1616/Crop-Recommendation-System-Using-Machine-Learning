# app.py
from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd

# Initialize Flask app
app = Flask(__name__)

# Load models and data
kmeans_model = joblib.load( "kmeans_model.lb")
std_scaler = joblib.load("scaler.lb")
df = pd.read_csv(r"C:\Users\Hp\Desktop\Training\Crop Monitoring\filter_data")

# Home route
@app.route('/')
def home():
    return render_template('home.html')

# Page routes
@app.route('/suggestion')
def suggestion():
    return render_template('suggestion.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/quiz')
def quiz():
    return render_template('quiz.html')

@app.route('/experience')
def experience():
    return render_template('experience.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

# Route to handle experience data submission
@app.route('/experience_data', methods=["POST"])
def experience_data():
    if request.method == "POST":
        name = request.form.get('name')
        email = request.form.get('email')
        experience = request.form.get('experience')
        return jsonify({'message': 'Experience data received successfully'}), 200

# Route to handle contact information submission
@app.route('/contact_info', methods=["POST"])
def contact_info():
    if request.method == "POST":
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        return jsonify({'message': 'Contact information received successfully'}), 200

# Route for crop suggestion submission
@app.route('/submit', methods=['POST'])
def submit():
    if request.method == "POST":
        nitrogen = int(request.form.get('nitrogen'))
        phosphorus = int(request.form.get('phosphorus'))
        potassium = int(request.form.get('potassium'))
        temperature = float(request.form.get('temperature'))
        humidity = float(request.form.get('humidity'))
        ph = float(request.form.get('ph'))
        rainfall = float(request.form.get('rainfall'))

        # Process the input data
        unseen_data = [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]]
        transformed_data = std_scaler.transform(unseen_data)
        cluster = kmeans_model.predict(transformed_data)[0]
        suggestion_crops = list(df[df["label_or_cluster_8"] == cluster]["label"].unique())

        return render_template("output.html",
                               nitrogen=nitrogen,
                               phosphorus=phosphorus,
                               potassium=potassium,
                               temperature=temperature,
                               humidity=humidity,
                               ph=ph,
                               rainfall=rainfall,
                               suggestion_crops=suggestion_crops)

if __name__ == '__main__':
    app.run(debug=True)
