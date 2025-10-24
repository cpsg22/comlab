from flask import Flask, render_template

app = Flask (__name__)

@app.route('/') #Routing for Index or Home
def index():
    #this function redirects user to index.html
    return render_template('index.html')


if __name__ ==  '__main__':
    app.run(debug=True)


