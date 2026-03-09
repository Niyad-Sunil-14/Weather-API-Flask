from flask import Flask,render_template,request
import requests

app = Flask(__name__)


@app.route('/',methods =['GET','POST'])
def home():
    q="Delhi"

    if request.method == 'POST':
        q=request.form.get('q')

    api="https://api.openweathermap.org/data/2.5/weather"   
    params ={
        'q':q,
        'appid': '33754a3103a06f52d100974d0b115d99',
        'units': 'metric'
    }
    data = requests.get(api,params=params)

    if data.status_code == 200:
        res = data.json()
        return render_template('index.html', data=res)
    else:
        return render_template('error.html')

if __name__ == '__main__':
    app.run(debug=True)