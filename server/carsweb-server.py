from flask import Flask, jsonify
from peewee import *
from flask_restful import Resource, Api, reqparse 

app = Flask(__name__)
api = Api(app)

db = SqliteDatabase('carsweb.db')

class BaseModel(Model):
    class Meta:
        database = db

class TBCarsWeb(BaseModel):
    carname = TextField()
    carbrand = TextField() 
    carmodel = TextField()
    carprice = TextField()

def create_tables():
    with db:
        db.create_tables([TBCarsWeb])

@app.route('/')
def masukkeindeks():
    return "Server Ready"

@app.route('/read')
def readdata():
    rows = TBCarsWeb.select()    
    datas=[]

    for row in rows:
        datas.append({
            'id':row.id,
            'carname':row.carname,
            'carbrand':row.carbrand,
            'carmodel':row.carmodel,
            'carprice':row.carprice
        })
    return jsonify(datas)

class CAR(Resource):
    def get(self):
        rows = TBCarsWeb.select()    
        datas=[]

        for row in rows:
            datas.append({
            'id':row.id,
            'carname':row.carname,
            'carbrand':row.carbrand,
            'carmodel':row.carmodel,
            'carprice':row.carprice
        })
        return jsonify(datas)

    def post(self):
        parserData = reqparse.RequestParser()
        parserData.add_argument('carname')
        parserData.add_argument('carbrand')
        parserData.add_argument('carmodel')
        parserData.add_argument('carprice')

        parserAmbilData = parserData.parse_args()

        fName = parserAmbilData.get('carname')
        fBrand = parserAmbilData.get('carbrand')
        fModel = parserAmbilData.get('carmodel')
        fPrice = parserAmbilData.get('carprice')

        car_simpan = TBCarsWeb.create(
            carname = fName,
            carbrand = fBrand, 
            carmodel = fModel,
            carprice = fPrice
            )

        rows = TBCarsWeb.select()    
        datas=[]
        for row in rows:
            datas.append({
                'id':row.id,
                'carname':row.carname,
                'carbrand':row.carbrand,
                'carmodel':row.carmodel,
                'carprice':row.carprice
            })
        return jsonify(datas)

    def delete(self):
        parserData = reqparse.RequestParser()
        parserData.add_argument('carname')

        parserAmbilData = parserData.parse_args()

        fName = parserAmbilData.get('carname') 

        car_delete = TBCarsWeb.delete().where(TBCarsWeb.carname==fName)
        car_delete.execute()

        rows = TBCarsWeb.select()    
        datas=[]
        for row in rows:
            datas.append({
                'id':row.id,
                'carname':row.carname,
                'carbrand':row.carbrand,
                'carmodel':row.carmodel,
                'carprice':row.carprice
            })
        return jsonify(datas)

# ── Resource by ID (GET detail / PUT update / DELETE by id) ──────────────────
class CARID(Resource):
    def _get_car_or_404(self, car_id):
        try:
            return TBCarsWeb.get_by_id(car_id)
        except TBCarsWeb.DoesNotExist:
            return None

    def get(self, car_id):
        car = self._get_car_or_404(car_id)
        if car is None:
            return {"status": "error", "message": "Car not found"}, 404
        return jsonify({"status": "success", "data": {
            "id": car.id, "carname": car.carname,
            "carbrand": car.carbrand, "carmodel": car.carmodel, "carprice": car.carprice
        }})

    def put(self, car_id):
        parserData = reqparse.RequestParser()
        parserData.add_argument('carname')
        parserData.add_argument('carbrand')
        parserData.add_argument('carmodel')
        parserData.add_argument('carprice')
        args = parserData.parse_args()

        car = self._get_car_or_404(car_id)
        if car is None:
            return {"status": "error", "message": "Car not found"}, 404

        if args.get('carname'):  car.carname  = args['carname']
        if args.get('carbrand'): car.carbrand = args['carbrand']
        if args.get('carmodel'): car.carmodel = args['carmodel']
        if args.get('carprice'): car.carprice = args['carprice']
        car.save()
        return {"status": "success", "message": "Car updated", "id": car_id}, 200

    def delete(self, car_id):
        car = self._get_car_or_404(car_id)
        if car is None:
            return {"status": "error", "message": "Car not found"}, 404
        car.delete_instance()
        return {"status": "success", "message": "Car deleted"}, 200


# ── Search endpoint ───────────────────────────────────────────────────────────
@app.route('/cars/search')
def search_cars():
    from flask import request as req
    keyword = req.args.get('q', '').strip()
    rows = TBCarsWeb.select().where(
        TBCarsWeb.carname.contains(keyword) |
        TBCarsWeb.carbrand.contains(keyword) |
        TBCarsWeb.carmodel.contains(keyword)
    ) if keyword else TBCarsWeb.select()
    datas = [{
        'id': r.id, 'carname': r.carname,
        'carbrand': r.carbrand, 'carmodel': r.carmodel, 'carprice': r.carprice
    } for r in rows]
    return jsonify({"status": "success", "count": len(datas), "data": datas})


api.add_resource(CAR,   '/cars/', endpoint="cars/")
api.add_resource(CARID, '/cars/<int:car_id>', endpoint="car_id")

if __name__ == '__main__':
    create_tables()
    app.run(
        host = '0.0.0.0',
        debug = 'True',
        port=5012
        )