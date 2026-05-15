from flask import Flask,request,jsonify,render_template
app=Flask(__name__)

@app.route("/")
def home():
    return render_template("register.html")

@app.route("/register",methods=["POST"])
def register():
    data=request.get_json()

    username=data['username']
    age=data['age']
    return jsonify({"message":'Data recieved successfully.',"username":username,"age":age})






if __name__=="__main__":
    app.run(debug=True)