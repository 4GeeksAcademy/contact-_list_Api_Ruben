from flask import Flask
from routes.ContactRoutes import contacts_bp

app = Flask(__name__)
# @app.route('/')
# def hello_world():
#     return "<p>Hello, World!</p>"

app.register_blueprint(contacts_bp)














#Lo ultimo
    
if __name__=="__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
