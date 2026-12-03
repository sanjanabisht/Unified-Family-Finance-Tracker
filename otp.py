from flask import *
from flask_mail import *
from random import *

app = Flask(__name__)
#mail = Mail(app)


app.config["MAIL_SERVER"]='smtp.gmail.com'
app.config["MAIL_PORT"] = 587
app.config["MAIL_USERNAME"] = 'sanjanabisht208@gmail.com'
app.config["MAIL_PASSWORD"]= 'haar apzp qoqj ozxn'
app.config["MAIL_USE_TLS"] = True
app.config["MAIL_USE_SSL"] = False


mail = Mail(app)
otp = randint(000000,999999)

@app.route("/")
def index():
    return render_template("verification.html")

# @app.route('/verify',methods = ["POST"])
# def verify():
#     email = request.form["email"]

#     msg = Message('OTP',sender = 'family005778@gmail.com', recipients = [email])
#     msg.body = str(otp)
#     mail.send(msg)
#     return render_template('verify.html')

# @app.route('/send_otp', methods=['POST'])
# def send_otp():
#     data = request.get_json()
#     email = data.get("email")

#     msg = Message(
#         'OTP',
#         sender='sanjanabisht208@gmail.com',
#         recipients=[email]
#     )

#     msg.body = str(otp)
#     mail.send(msg)

#     return jsonify({"status": "success"})

@app.route('/send_otp', methods=['POST'])
def send_otp():
    data = request.get_json()
    email = data.get("email")

    print("Recipient:", email)
    print("OTP:", otp)

    msg = Message(
        "OTP",
        sender="sanjanabisht208@gmail.com",
        recipients=[email]
    )

    msg.body = f"Your OTP is: {otp}"

    mail.send(msg)

    print("Mail sent!")

    return jsonify({"status": "success"})


@app.route('/verify_otp', methods=['POST'])
def verify_otp():
    data = request.get_json()
    user_otp = data.get("otp")

    if str(user_otp) == str(otp):
        return jsonify({"status": "success"})
    else:
        return jsonify({"status": "failure"})
    
# @app.route('/validate',methods = ["POST"])
# def validate():
#     user_otp = request.form['otp']
#     if otp == int(user_otp):
#         return "<h3>Email verified successfully</h3>"
#     return "<h3>failure</h3>"
    
    
if __name__ == "__main__":
    app.run(debug = True)
