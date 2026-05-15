from flask import Flask,request,jsonify,render_template,json
app=Flask(__name__)


@app.route("/")
def first():
  
  return  render_template("Get.html")

@app.route('/info', methods=['GET'])
def home():
    data=[{"Name":'Bernard Amoah',"Class":'JHS'},
          {"Name":'Emmanuel Ampofo', "Class":'JHS'},
          {"Name":'Edmund Brefo',"Class":'JHS'},
          {"Name":'Evan Adado',"Class":'JHS'}]
    
    return  jsonify(data[1])



if __name__=="__main__":
    app.run(debug=True)
