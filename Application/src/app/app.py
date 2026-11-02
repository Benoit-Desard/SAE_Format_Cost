from flask import Flask

app = Flask(__name__)

#* config options
app.config.from_object('config') #? to get a variable, type "app.config['VARIABLE']"

#TODO: put database link code here