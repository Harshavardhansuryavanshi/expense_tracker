# 💰 Personal Expense Tracker

A **Personal Expense Tracker** web application built using **Python Flask, MySQL, HTML, CSS, JavaScript, and Bootstrap 5**. This application helps users manage their daily income and expenses, monitor their financial balance, and generate expense reports.

---

## 🚀 Features

* 🔐 User Registration & Login
* 👤 Secure User Authentication
* 💵 Add Income
* 💸 Add Expenses
* ✏️ Edit Income & Expense Records
* 🗑️ Delete Income & Expense Records
* 📊 Dashboard with Total Income, Total Expenses, and Current Balance
* 📈 Expense Reports with Charts
* 👤 User Profile Management
* 🔒 Change Password
* 📱 Responsive Design using Bootstrap 5

---

## 🛠️ Technologies Used

### Frontend

* HTML5
* CSS3
* JavaScript
* Bootstrap 5

### Backend

* Python
* Flask

### Database

* MySQL

### Development Tools

* Visual Studio Code
* MySQL Workbench / XAMPP

---

## 📂 Project Structure

```text
ExpenseTracker/
│
├── app.py
├── config.py
├── requirements.txt
│
├── static/
│   ├── css/
│   │     style.css
│   ├── js/
│   │     script.js
│   └── images/
│
├── templates/
│   ├── index.html
│   ├── register.html
│   ├── login.html
│   ├── dashboard.html
│   ├── add_income.html
│   ├── add_expense.html
│   ├── income_list.html
│   ├── expense_list.html
│   ├── report.html
│   └── profile.html
│
└── database/
      expense_tracker.sql
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/ExpenseTracker.git
```

### 2. Move into the Project Folder

```bash
cd ExpenseTracker
```

### 3. Create a Virtual Environment (Optional)

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Create the Database

* Open MySQL.
* Create a database named:

```sql
expense_tracker
```

* Import the SQL file located in:

```text
database/expense_tracker.sql
```

### 6. Update Database Configuration

Edit `config.py`:

```python
MYSQL_HOST = "localhost"
MYSQL_USER = "root"
MYSQL_PASSWORD = ""
MYSQL_DB = "expense_tracker"
```

Replace the values with your MySQL credentials if necessary.

### 7. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## 📊 Modules

* Home
* User Registration
* User Login
* Dashboard
* Income Management
* Expense Management
* Reports
* Profile
* Logout

---

## 🗄️ Database Tables

* users
* income
* expense

---

## 📷 Screenshots

Add screenshots of the following pages:

* Home Page
* Registration Page
* Login Page
* Dashboard
* Add Income
* Add Expense
* Income List
* Expense List
* Reports
* Profile

---

## 🔮 Future Enhancements

* Budget Planning
* Monthly Expense Alerts
* Export Reports to PDF and Excel
* Email Notifications
* Multi-user Roles
* Dark Mode
* Receipt Image Upload
* AI-based Expense Analysis

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push to your branch.
5. Open a Pull Request.

---

## 📄 License

This project is intended for educational and learning purposes. You may modify and use it for personal or academic projects.

---

## 👨‍💻 Author

**Harsha**

If you found this project helpful, consider giving it a ⭐ on GitHub.
