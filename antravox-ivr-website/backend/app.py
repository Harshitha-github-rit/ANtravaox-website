from flask import Flask, request, render_template, redirect, url_for
import psycopg2

app = Flask(__name__)

# ================= ROUTES =================

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/careers')
def careers():
    return render_template('careers.html')


@app.route('/get-started')
def get_started():
    return render_template('Get_Started.html')


@app.route('/apply')
def apply():
    role = request.args.get('role')
    return render_template('apply.html', role=role)


@app.route('/success')
def success():
    return render_template('success.html')


# ============== DATABASE CONNECTION ==============

try:
    conn = psycopg2.connect(
        host="localhost",
        database="client_login_and_access",
        user="postgres",
        password="Mansha@18",
        port="5432"
    )
    print(" Database connected successfully")
except Exception as e:
    print("Database connection failed:", e)


# ============== FORM SUBMISSION ==============

@app.route('/submit', methods=['POST'])
def submit():
    try:
        name = request.form.get('Student_Name')
        email = request.form.get('Student_Email')
        qualification = request.form.get('Student_Qualification')
        role = request.form.get('Student_Role')
        gender = request.form.get('Student_Gender')
        college = request.form.get('Student_College_University')
        branch = request.form.get('Student_Branch')

        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO applications
            (Student_Name, Student_Email, Student_Qualification, Student_Role,
             Student_Gender, Student_College_University, Student_Branch)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (name, email, qualification, role, gender, college, branch))

        conn.commit()
        cursor.close()

        return redirect(url_for('success'))

    except Exception as e:
        return f"Database Error: {str(e)}"
    


# === Get Started ====

@app.route('/submit-get-started', methods=['POST'])
def submit_get_started():
    try:
        name = request.form.get('name')
        email = request.form.get('email')

        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO get_started_requests (name, email) VALUES (%s, %s)",
            (name, email)
        )
        conn.commit()
        cursor.close()

        return render_template("success.html")

    except Exception as e:
        conn.rollback()
        return f"Database Error: {str(e)}"
    
# ======== contact ========

@app.route('/submit-contact', methods=['POST'])
def submit_contact():
    try:
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        service = request.form.get('service')
        message = request.form.get('message')

        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO public.contact_messages 
            (full_name, email, service, message)
            VALUES (%s, %s, %s, %s)
        """, (full_name, email, service, message))

        conn.commit()
        cursor.close()

        return render_template("success.html")

    except Exception as e:
        conn.rollback()
        return f"Database Error: {str(e)}"

# ===== know more ==== #

@app.route('/ivr')
def ivr():
    return render_template('ivr.html')

@app.route('/messaging')
def messaging():
    return render_template('messaging.html')

@app.route('/sip')
def sip():
    return render_template('sip.html')

@app.route('/voip')
def voip():
    return render_template('voip.html')

@app.route('/ai-ivr')
def ai_ivr():
    return render_template('ai_ivr.html')

@app.route('/ai-agent')
def ai_agent():
    return render_template('ai_agent.html')


# ============== RUN APP ==============

if __name__ == '__main__':
    app.run(debug=True)
