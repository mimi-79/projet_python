from flask import Flask
app = Flask(__name__)
@app.route ('/acme/')
def index():
    return 'Bienvenue!'
if __name__ == '__main__':
    app.run(debug=True,port=5000)