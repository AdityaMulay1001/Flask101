#import flask
from flask import Flask

#create flask instance
app = Flask(__name__)

#define function and route
@app.route('/')
def home():
    return "hello From Aditya Welcome to my page "

@app.route('/about')
def about():
    return """<h1>HI GUYS I AM ADITYA</h1><br>
              <h2> NAMASKAR MANDALI KASE AHAT</h2>
              <h3>KHEMCHO GUYS , MAJAMA ?</h3>"""

@app.route('/data')
def data():
    user_info="hello  how are you and is this  correct please verify. Thank you!"
    return user_info
    

#trigger the flask app
if __name__=='__main__':
    app.run(debug = True)