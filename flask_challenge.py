from flask import Flask

app = Flask(__name__)

def celsius_to_fahrenheit(celsius):
    return float(celsius) * 9 / 5 + 32

@app.route('/f/<celsius>')
def convert_temperature(celsius):
    fahrenheit = celsius_to_fahrenheit(celsius)
    return f"{celsius}°C is {fahrenheit:.2f}°F"

if __name__ == '__main__':
    app.run(debug=True)
