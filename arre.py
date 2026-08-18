from flask import Flask

semleliteApp = Flask(__name__)

@semleliteApp.route('/')
def home():
    return '<h1>welcome to the party,pal</h1>'

if __name__ == '__main__':
    semleliteApp.run(port=5000, debug =True)
    