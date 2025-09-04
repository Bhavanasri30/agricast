from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/forecasting')
def forecasting():
    return render_template('forecasting.html')

@app.route('/irrigation_tips')
def irrigation_tips():
    return render_template('irrigation_tips.html')

@app.route('/market_prices')
def market_prices():
    return render_template('market_prices.html')

@app.route('/about')
def about():
    return render_template('about.html')

# Add more routes as needed

if __name__ == '__main__':
    app.run(debug=True)
    