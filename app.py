from flask import Flask, render_template
import os
app = Flask(__name__)

#PORT = os.environ.get('PORT', 8000) for chnaging port

@app.route('/')
def index():

    env=dict(os.environ)

    print(env)

    return render_template('index.html',env = env)
if __name__ =='__main__':
    app.run(debug=True, host="0.0.0.0", port=5000)
    #app.run(debug=True, host="0.0.0.0", port=PORT)
   


