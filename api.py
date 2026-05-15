from flask import Flask,request,jsonify
app=Flask(__name__)
user=[{"Id":1, "name":'Kofi'},
      {"Id":2, "name":'John'},
      {"Id":3, "name":'Sebastian'},
      {"Id":4, "name":'Bismark'}
      
      ]

@app.route('/')
def home():
    return "Hello Api!"

@app.route('/Home/<int:user_id>', methods=["GET"])
def ind(user_id):
    for name in user:
        if name['Id']==user_id:
             return jsonify(name)
        
    return '{"message":"User not found!"}'

if __name__=='__main__':
    app.run(debug=True)           