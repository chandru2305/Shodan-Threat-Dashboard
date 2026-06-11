from flask import Flask, render_template, jsonify, send_file
import pandas as pd
import io

app = Flask(__name__)


mock_data = [
    {"ip": "103.21.244.1", "port": 80, "org": "BSNL", "lat": 28.61, "lon": 77.20, "service": "HTTP"},
    {"ip": "103.25.56.2", "port": 22, "org": "Airtel", "lat": 19.07, "lon": 72.87, "service": "SSH"},
    {"ip": "103.40.33.3", "port": 3389, "org": "Jio", "lat": 13.08, "lon": 80.27, "service": "RDP"},
    {"ip": "103.10.44.4", "port": 443, "org": "ACT", "lat": 12.97, "lon": 77.59, "service": "HTTPS"}
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/data')
def data():
    return jsonify(mock_data)

@app.route('/export')
def export():
    df = pd.DataFrame(mock_data)
    buffer = io.StringIO()
    df.to_csv(buffer, index=False)
    buffer.seek(0)
    return send_file(
        io.BytesIO(buffer.getvalue().encode()),
        mimetype='text/csv',
        as_attachment=True,
        download_name='devices.csv'
    )

if __name__ == '__main__':
    app.run(debug=True)
