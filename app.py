from flask import Flask, render_template

app = Flask(__name__, template_folder='templates', static_folder='static')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/history')
def history():
    return render_template('history.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/map')
def map_page():
    return render_template('map.html')

@app.route('/monuments')
def monuments():
    return render_template('monuments.html')

@app.route('/tourism')
def tourism():
    return render_template('tourism.html')


if __name__ == '__main__':
    app.run(debug=True)