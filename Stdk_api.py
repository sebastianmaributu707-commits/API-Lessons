from flask import Flask,jsonify,request
app=Flask(__name__)
Data=[{"Id": 1, "name":'Marbutot Sebastian', "gender":'Male', "course":['Discrete math','Calculus'] },
     {"Id": 2, "name":'Tipok Felicia',"gender":"Female","course":['Emath','Biology','Chemistry']},
     {"Id":3, "name":'Patience Amoako',"gender":'Female',"course":['Cmath','English','Physics']}]
@app.route("/")
def home():
    return "<h1>This is the home page of the school"

@app.route("/Students",methods={'GET'})
def std():
    name=request.args.get(Data[1]['name'])
    return jsonify({"result":name})
    #return jsonify(Data[1][course])





if __name__=="__main__":
    app.run(debug=True)
