import os

from flask import Flask, render_template, json, request, session, redirect
from flaskext.mysql import MySQL
from werkzeug.security import generate_password_hash, check_password_hash


mysql = MySQL()
app = Flask(__name__)


# =========================
# MySQL Configuration
# =========================

app.config['MYSQL_DATABASE_USER'] = os.getenv('MYSQL_USER')
app.config['MYSQL_DATABASE_PASSWORD'] = os.getenv('MYSQL_PASSWORD')
app.config['MYSQL_DATABASE_DB'] = os.getenv('MYSQL_DATABASE')
app.config['MYSQL_DATABASE_HOST'] = os.getenv('MYSQL_HOST', 'mysql')

mysql.init_app(app)


# =========================
# Flask Secret Key
# =========================

app.secret_key = os.getenv('SECRET_KEY')


# =========================
# Home Page
# =========================

@app.route('/')
def main():
    return render_template('index.html')


# =========================
# Signup Page
# =========================

@app.route('/signup')
def showSignUp():
    return render_template('signup.html')


# =========================
# Signin Page
# =========================

@app.route('/signin')
def showSignin():
    return render_template('signin.html')


# =========================
# Login
# =========================

@app.route('/api/validateLogin', methods=['POST'])
def validateLogin():

    con = None
    cursor = None

    try:
        _username = request.form['inputEmail']
        _password = request.form['inputPassword']

        con = mysql.connect()
        cursor = con.cursor()

        cursor.callproc('sp_validateLogin', (_username,))

        data = cursor.fetchall()

        if len(data) > 0:

            if check_password_hash(str(data[0][3]), _password):
                session['user'] = data[0][0]
                return redirect('/userhome')

            else:
                return render_template(
                    'error.html',
                    error='Wrong Email address or Password'
                )

        else:
            return render_template(
                'error.html',
                error='Wrong Email address or Password'
            )

    except Exception as e:
        return render_template(
            'error.html',
            error=str(e)
        )

    finally:

        if cursor:
            cursor.close()

        if con:
            con.close()


# =========================
# Signup API
# =========================

@app.route('/api/signup', methods=['POST'])
def signUp():

    conn = None
    cursor = None

    try:

        _name = request.form['inputName']
        _email = request.form['inputEmail']
        _password = request.form['inputPassword']

        # Validate received values
        if _name and _email and _password:

            # Connect to MySQL
            conn = mysql.connect()
            cursor = conn.cursor()

            # Hash password
            _hashed_password = generate_password_hash(_password)

            # Call stored procedure
            cursor.callproc(
                'sp_createUser',
                (_name, _email, _hashed_password)
            )

            data = cursor.fetchall()

            # User created successfully
            if len(data) == 0:

                conn.commit()

                return json.dumps({
                    'message': 'User created successfully !'
                })

            # Username already exists
            else:

                return json.dumps({
                    'error': str(data[0])
                })

        else:

            return json.dumps({
                'html': '<span>Enter the required fields</span>'
            })

    except Exception as e:

        return json.dumps({
            'error': str(e)
        })

    finally:

        if cursor:
            cursor.close()

        if conn:
            conn.close()


# =========================
# User Home
# =========================

@app.route('/userhome')
def userHome():

    if session.get('user'):
        return render_template('userhome.html')

    else:
        return render_template(
            'error.html',
            error='Unauthorized Access'
        )


# =========================
# Logout
# =========================

@app.route('/logout')
def logout():

    session.pop('user', None)

    return redirect('/')


# =========================
# Run Flask Application
# =========================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )