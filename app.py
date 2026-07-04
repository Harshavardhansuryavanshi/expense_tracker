from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_mysqldb import MySQL
from werkzeug.security import generate_password_hash, check_password_hash
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

mysql = MySQL(app)

# ==========================
# HOME
# ==========================
@app.route('/')
def index():
    return render_template('index.html')


# ==========================
# REGISTER
# ==========================
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        cur = mysql.connection.cursor()

        cur.execute(
            "SELECT * FROM users WHERE email=%s",
            (email,)
        )

        user = cur.fetchone()

        if user:
            flash("Email already exists!", "danger")
            return redirect(url_for('register'))

        hashed_password = generate_password_hash(password)

        cur.execute("""
            INSERT INTO users(name,email,password)
            VALUES(%s,%s,%s)
        """, (name, email, hashed_password))

        mysql.connection.commit()

        cur.close()

        flash("Registration Successful", "success")

        return redirect(url_for('login'))

    return render_template('register.html')


# ==========================
# LOGIN
# ==========================
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        cur = mysql.connection.cursor()

        cur.execute(
            "SELECT * FROM users WHERE email=%s",
            (email,)
        )

        user = cur.fetchone()

        cur.close()

        if user and check_password_hash(user['password'], password):

            session['logged_in'] = True
            session['user_id'] = user['id']
            session['user_name'] = user['name']

            flash("Login Successful", "success")

            return redirect(url_for('dashboard'))

        flash("Invalid Email or Password", "danger")

    return render_template('login.html')


# ==========================
# LOGOUT
# ==========================
@app.route('/logout')
def logout():

    session.clear()

    flash("Logged Out Successfully", "success")

    return redirect(url_for('login'))


# ==========================
# DASHBOARD
# ==========================
@app.route('/dashboard')
def dashboard():

    if 'logged_in' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']

    cur = mysql.connection.cursor()

    # Total Income
    cur.execute("""
        SELECT IFNULL(SUM(amount),0) AS total_income
        FROM income
        WHERE user_id=%s
    """, (user_id,))
    income = cur.fetchone()

    # Total Expense
    cur.execute("""
        SELECT IFNULL(SUM(amount),0) AS total_expense
        FROM expense
        WHERE user_id=%s
    """, (user_id,))
    expense = cur.fetchone()

    total_income = income['total_income']
    total_expense = expense['total_expense']
    balance = total_income - total_expense

    cur.close()

    return render_template(
        "dashboard.html",
        income=total_income,
        expense=total_expense,
        balance=balance,
        name=session['user_name']
    )

# ==========================
# ADD INCOME
# ==========================
@app.route('/add_income', methods=['GET', 'POST'])
def add_income():

    if 'logged_in' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':

        source = request.form['source']
        amount = request.form['amount']
        income_date = request.form['income_date']

        cur = mysql.connection.cursor()

        cur.execute("""
            INSERT INTO income(user_id, source, amount, income_date)
            VALUES(%s, %s, %s, %s)
        """, (
            session['user_id'],
            source,
            amount,
            income_date
        ))

        mysql.connection.commit()
        cur.close()

        flash("Income Added Successfully", "success")

        return redirect(url_for('income_list'))

    return render_template("add_income.html")


# ==========================
# VIEW INCOME
# ==========================
@app.route('/income_list')
def income_list():

    if 'logged_in' not in session:
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()

    cur.execute("""
        SELECT *
        FROM income
        WHERE user_id=%s
        ORDER BY income_date DESC
    """, (session['user_id'],))

    incomes = cur.fetchall()

    cur.close()

    return render_template(
        "income_list.html",
        incomes=incomes
    )


# ==========================
# EDIT INCOME
# ==========================
@app.route('/edit_income/<int:id>', methods=['GET', 'POST'])
def edit_income(id):

    if 'logged_in' not in session:
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()

    if request.method == 'POST':

        source = request.form['source']
        amount = request.form['amount']
        income_date = request.form['income_date']

        cur.execute("""
            UPDATE income
            SET
                source=%s,
                amount=%s,
                income_date=%s
            WHERE id=%s
            AND user_id=%s
        """, (
            source,
            amount,
            income_date,
            id,
            session['user_id']
        ))

        mysql.connection.commit()

        cur.close()

        flash("Income Updated Successfully", "success")

        return redirect(url_for('income_list'))

    cur.execute("""
        SELECT *
        FROM income
        WHERE id=%s
        AND user_id=%s
    """, (
        id,
        session['user_id']
    ))

    income = cur.fetchone()

    cur.close()

    if not income:
        flash("Income Record Not Found", "danger")
        return redirect(url_for('income_list'))

    return render_template(
        "add_income.html",
        income=income,
        edit=True
    )


# ==========================
# DELETE INCOME
# ==========================
@app.route('/delete_income/<int:id>')
def delete_income(id):

    if 'logged_in' not in session:
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()

    cur.execute("""
        DELETE FROM income
        WHERE id=%s
        AND user_id=%s
    """, (
        id,
        session['user_id']
    ))

    mysql.connection.commit()

    cur.close()

    flash("Income Deleted Successfully", "success")

    return redirect(url_for('income_list'))


# ==========================
# ADD EXPENSE
# ==========================
@app.route('/add_expense', methods=['GET', 'POST'])
def add_expense():

    if 'logged_in' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':

        category = request.form['category']
        amount = request.form['amount']
        description = request.form['description']
        expense_date = request.form['expense_date']

        cur = mysql.connection.cursor()

        cur.execute("""
            INSERT INTO expense
            (user_id, category, amount, description, expense_date)
            VALUES(%s,%s,%s,%s,%s)
        """, (
            session['user_id'],
            category,
            amount,
            description,
            expense_date
        ))

        mysql.connection.commit()
        cur.close()

        flash("Expense Added Successfully", "success")

        return redirect(url_for('expense_list'))

    return render_template("add_expense.html")


# ==========================
# EXPENSE LIST
# ==========================
@app.route('/expense_list')
def expense_list():

    if 'logged_in' not in session:
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()

    cur.execute("""
        SELECT *
        FROM expense
        WHERE user_id=%s
        ORDER BY expense_date DESC
    """, (session['user_id'],))

    expenses = cur.fetchall()

    cur.close()

    return render_template(
        "expense_list.html",
        expenses=expenses
    )


# ==========================
# EDIT EXPENSE
# ==========================
@app.route('/edit_expense/<int:id>', methods=['GET', 'POST'])
def edit_expense(id):

    if 'logged_in' not in session:
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()

    if request.method == 'POST':

        category = request.form['category']
        amount = request.form['amount']
        description = request.form['description']
        expense_date = request.form['expense_date']

        cur.execute("""
            UPDATE expense
            SET
                category=%s,
                amount=%s,
                description=%s,
                expense_date=%s
            WHERE id=%s
            AND user_id=%s
        """, (
            category,
            amount,
            description,
            expense_date,
            id,
            session['user_id']
        ))

        mysql.connection.commit()

        cur.close()

        flash("Expense Updated Successfully", "success")

        return redirect(url_for('expense_list'))

    cur.execute("""
        SELECT *
        FROM expense
        WHERE id=%s
        AND user_id=%s
    """, (
        id,
        session['user_id']
    ))

    expense = cur.fetchone()

    cur.close()

    if not expense:
        flash("Expense Record Not Found", "danger")
        return redirect(url_for('expense_list'))

    return render_template(
        "add_expense.html",
        expense=expense,
        edit=True
    )


# ==========================
# DELETE EXPENSE
# ==========================
@app.route('/delete_expense/<int:id>')
def delete_expense(id):

    if 'logged_in' not in session:
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()

    cur.execute("""
        DELETE FROM expense
        WHERE id=%s
        AND user_id=%s
    """, (
        id,
        session['user_id']
    ))

    mysql.connection.commit()

    cur.close()

    flash("Expense Deleted Successfully", "success")

    return redirect(url_for('expense_list'))

# ========================= Routes start ==========================
# ==========================
# REPORTS
# ==========================
@app.route('/report')
def report():

    if 'logged_in' not in session:
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()

    # Total Income
    cur.execute("""
        SELECT IFNULL(SUM(amount),0) AS total_income
        FROM income
        WHERE user_id=%s
    """, (session['user_id'],))
    income = cur.fetchone()

    # Total Expense
    cur.execute("""
        SELECT IFNULL(SUM(amount),0) AS total_expense
        FROM expense
        WHERE user_id=%s
    """, (session['user_id'],))
    expense = cur.fetchone()

    # Category Wise Expense
    cur.execute("""
        SELECT category,
               SUM(amount) AS total
        FROM expense
        WHERE user_id=%s
        GROUP BY category
    """, (session['user_id'],))

    categories = cur.fetchall()

    cur.close()

    return render_template(
        "report.html",
        income=income,
        expense=expense,
        categories=categories
    )


# ==========================
# PROFILE
# ==========================
@app.route('/profile', methods=['GET', 'POST'])
def profile():

    if 'logged_in' not in session:
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()

    if request.method == "POST":

        name = request.form['name']
        email = request.form['email']

        cur.execute("""
            UPDATE users
            SET name=%s,
                email=%s
            WHERE id=%s
        """, (
            name,
            email,
            session['user_id']
        ))

        mysql.connection.commit()

        session['user_name'] = name

        flash("Profile Updated Successfully", "success")

    cur.execute("""
        SELECT *
        FROM users
        WHERE id=%s
    """, (session['user_id'],))

    user = cur.fetchone()

    cur.close()

    return render_template(
        "profile.html",
        user=user
    )


# ==========================
# CHANGE PASSWORD
# ==========================
@app.route('/change_password', methods=['POST'])
def change_password():

    if 'logged_in' not in session:
        return redirect(url_for('login'))

    old_password = request.form['old_password']
    new_password = request.form['new_password']

    cur = mysql.connection.cursor()

    cur.execute("""
        SELECT password
        FROM users
        WHERE id=%s
    """, (session['user_id'],))

    user = cur.fetchone()

    if not check_password_hash(user['password'], old_password):

        flash("Old Password Incorrect", "danger")

        cur.close()

        return redirect(url_for('profile'))

    new_hash = generate_password_hash(new_password)

    cur.execute("""
        UPDATE users
        SET password=%s
        WHERE id=%s
    """, (
        new_hash,
        session['user_id']
    ))

    mysql.connection.commit()

    cur.close()

    flash("Password Changed Successfully", "success")

    return redirect(url_for('profile'))


# ==========================
# RUN APPLICATION
# ==========================

if __name__ == "__main__":
    app.run(debug=True)