from flask import Flask,request, url_for, redirect, render_template
import pickle
import numpy as np

app = Flask(__name__)

test=pickle.load(open('test1.pkl','rb'))


@app.route('/')
def hello_world():
    return render_template("t.html")

@app.route('/predict',methods=['POST','GET'])
def predict():
    try:
        int_features=[float(x) for x in request.form.values()]
        if len(int_features) != 7:
            return render_template('t.html', pred="Error: Please provide exactly 7 features.")
        final=np.array(int_features).reshape(1, -1)
        print("Features:", int_features)
        prediction=test.predict(final)[0]
        if prediction == 0:
            return render_template('t.html',pred="Probability of accident severity is : Minor")
        else:
            return render_template('t.html',pred="Probability of accident severity is : Major")
    except Exception as e:
        print(f"Error: {e}")
        return render_template('t.html', pred=f"Prediction error: {str(e)}")

@app.route('/Map')
def map1():
    return render_template("map.html")    

@app.route('/Graphs')
def graph():
    return render_template("graph.html")

@app.route('/Map1')
def map2():
    return render_template("ur.html")

@app.route('/Map2')
def map3():
    return render_template("bs.html")

@app.route('/Map3')
def map4():
    return render_template("hm.html")

@app.route('/Pie')
def pie():
    return render_template("pie.html")


if __name__=="__main__":
    app.run(debug=True, port=5000, host='127.0.0.1')
