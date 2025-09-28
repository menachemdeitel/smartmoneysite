from flask import Flask, render_template, request, redirect, url_for, session
app = Flask(__name__)
app.secret_key = "replace_this_with_a_random_secret"

@app.route("/")
def home():
    lang = session.get("lang","he")
    return render_template("home.html", lang=lang)

@app.route("/set_language/<lang>")
def set_language(lang):
    session['lang'] = lang
    return redirect(request.referrer or url_for('home'))

@app.route("/budget", methods=['GET','POST'])
def budget():
    lang = session.get("lang","he")
    return render_template("budget.html", lang=lang)

@app.route("/tips", methods=['GET','POST'])
def tips():
    lang = session.get("lang","he")
    result = None
    if request.method == 'POST':
        q1 = request.form.get('q1')
        q2 = request.form.get('q2')
        # very simple logic for demo
        if q1=='safe' and q2=='long':
            result = "משקיע זהיר" if lang=='he' else "Safe investor"
        elif q1=='risky' and q2=='short':
            result = "משקיע הרפתקן" if lang=='he' else "Adventurous investor"
        else:
            result = "איזון" if lang=='he' else "Balanced"
    return render_template("tips.html", lang=lang, result=result)

@app.route("/invest")
def invest():
    lang = session.get("lang","he")
    return render_template("invest.html", lang=lang)

@app.route("/game")
def game():
    lang = session.get("lang","he")
    return render_template("game.html", lang=lang)

@app.route("/coffee", methods=['GET','POST'])
def coffee():
    lang = session.get("lang","he")
    yearly = None
    if request.method=='POST':
        try:
            price = float(request.form.get('price',0))
            freq = int(request.form.get('freq',0))
            yearly = round(price * freq * 365,2)
        except:
            yearly = None
    return render_template("coffee.html", lang=lang, result=yearly)

@app.route("/quiz", methods=['GET','POST'])
def quiz():
    lang = session.get("lang","he")
    score = None
    if request.method=='POST':
        score=0
        if request.form.get('q1')=='save': score+=1
        if request.form.get('q2')=='stocks': score+=1
    return render_template("quiz.html", lang=lang, score=score)

@app.route("/loan", methods=['GET','POST'])
def loan():
    lang = session.get("lang","he")
    result=None
    if request.method=='POST':
        try:
            principal = float(request.form.get('principal',0))
            yearly_rate = float(request.form.get('rate',0))/100
            years = int(request.form.get('years',1))
            # monthly payment formula
            r = yearly_rate/12
            n = years*12
            if r==0:
                payment = principal/n
            else:
                payment = principal * (r*(1+r)**n)/((1+r)**n-1)
            result = round(payment,2)
        except:
            result=None
    return render_template("loan.html", lang=lang, payment=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
