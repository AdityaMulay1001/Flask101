"""#import flask
from flask import Flask

#create flask instance
app = Flask(__name__)
#define function and route
@app.route('/')
def home():
    return "hello"

#trigger the flask app
if __name__=='__main__':
    app.run()"""
#main2
import flask
from flask import Flask , jsonify , render_template

#create flask instance
app = Flask(__name__)

#define function and route
@app.route('/')
def home_page():
    return render_template("index.html")

@app.route('/about')
def about():
    return """<h1>HI GUYS I AM ADITYA</h1><br>
              <h2> NAMASKAR MANDALI KASE AHAT</h2>
              <h3>KHEMCHO GUYS , MAJAMA </h3>"""

@app.route('/data')
def data():
    user_info="hello please verify. Thank you!"
    return user_info
    

#trigger the flask app
if __name__=='__main__':
    app.run(debug = True)