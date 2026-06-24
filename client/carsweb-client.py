from flask import Flask, render_template, request, redirect, url_for
import json, requests

app = Flask(__name__)

global appType 

appType = 'Web Service'

@app.route('/')
def index():
    return render_template('index.html', appType=appType)

@app.route('/createcar')
def createcar():
    return render_template('createcar.html', appType=appType)

@app.route('/createcarsave',methods=['GET','POST'])
def createcarsave():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']

    datacar = {
        "carname" : fName,
        "carbrand" : fBrand, 
        "carmodel" : fModel,
        "carprice" : fPrice
    }
    
    datacar_json = json.dumps(datacar)

    alamatserver = "http://localhost:5012/cars/"
    
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}

    kirimdata = requests.post(alamatserver, data=datacar_json, headers=headers)

    return redirect(url_for('readcar'))


@app.route('/readcar')
def readcar():
    alamatserver = "http://localhost:5012/cars"
    datas = requests.get(alamatserver)

    rows = json.loads(datas.text)

    return render_template('readcar.html', rows=rows, appType=appType)

@app.route('/updatecar')
def updatecar():
    alamatserver = "http://localhost:5012/cars/"
    datas = requests.get(alamatserver)
    rows = json.loads(datas.text)
    return render_template('updatecar.html', rows=rows, appType=appType)

@app.route('/updatecarform/<int:car_id>')
def updatecarform(car_id):
    alamatserver = f"http://localhost:5012/cars/{car_id}"
    resp = requests.get(alamatserver)
    car = json.loads(resp.text).get('data', {})
    return render_template('updatecarform.html', car=car, appType=appType)

@app.route('/updatecarsave/<int:car_id>', methods=['GET', 'POST'])
def updatecarsave(car_id):
    datacar = {
        "carname":  request.form['carName'],
        "carbrand": request.form['carBrand'],
        "carmodel": request.form['carModel'],
        "carprice": request.form['carPrice'],
    }
    alamatserver = f"http://localhost:5012/cars/{car_id}"
    headers = {'Content-Type': 'application/json'}
    requests.put(alamatserver, json=datacar, headers=headers)
    return redirect(url_for('readcar'))

@app.route('/deletecar')
def deletecar():
    return render_template('deletecar.html', appType=appType)

@app.route('/deletecarsave', methods=['GET','POST'])
def deletecarsave():
    fName = request.form['carName']

    datacar = {
        "carname" : fName
    }
    
    datacar_json = json.dumps(datacar)

    alamatserver = "http://localhost:5012/cars/"
    
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}

    kirimdata = requests.delete(alamatserver, data=datacar_json, headers=headers)

    return redirect(url_for('readcar'))

@app.route('/searchcar')
def searchcar():
    keyword = request.args.get('q', '').strip()
    rows = []
    if keyword:
        alamatserver = f"http://localhost:5012/cars/search?q={keyword}"
        resp = requests.get(alamatserver)
        rows = json.loads(resp.text).get('data', [])
    return render_template('searchcar.html', rows=rows, query=keyword, appType=appType)

if __name__ == '__main__':
    
    app.run(
        host = '0.0.0.0',
        debug = 'True',
        port=5011
        )