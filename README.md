# SmartSpend

SmartSpend is a personal finance management application for recording income and expenses, managing monthly budgets, and reviewing financial activity through charts and summaries.

## Features

- **User accounts:** Register and sign in.
- **Dashboard:** View total income, total expenses, balance, transaction count, a monthly income-versus-expense chart, and recent transactions.
- **Transactions:** Add, view, edit, and delete income and expense entries.
- **Budgets:** Create monthly overall budgets or category-specific expense budgets, and monitor spending against each limit.
- **Analytics:** Review monthly income and expenses, expense categories, savings trends, and budget-versus-actual spending.
- **Appearance:** Switch between light and dark themes.

Predefined categories include Salary, Freelancing, Business, Other Income, Food, Travel, Shopping, Entertainment, Bills, and Gifts.

## Technology Stack

**Frontend:** HTML, CSS, Vanilla JavaScript, Chart.js  
**Backend:** Python, Django, Django REST Framework, Simple JWT, django-cors-headers, python-dotenv  
**Database:** MySQL

## Project Structure

```text
SmartSpend/
├── backend/
│   ├── accounts/          # User registration and account APIs
│   ├── config/            # Django settings and URL configuration
│   ├── finance/           # Transactions, categories, budgets, and analytics APIs
│   ├── manage.py
│   └── .env               # Local environment configuration (do not commit)
└── frontend/
    ├── css/
    ├── js/                # Frontend scripts and API integration
    ├── pages/             # Dashboard, transactions, budgets, analytics, registration
    └── index.html         # Login page
```

## Getting Started

### 1. Requirements

- Python
- MySQL Server
- Visual Studio Code
- VS Code Live Server extension

### 2. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/SmartSpend.git
cd SmartSpend
```

Replace `YOUR_USERNAME` with your GitHub username.

### 3. Set up the backend

Open a terminal in the project folder:

```bash
cd backend
```

Create and activate a virtual environment.

**Windows PowerShell:**

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install django djangorestframework djangorestframework-simplejwt django-cors-headers python-dotenv mysqlclient
```

### 4. Configure MySQL

Start MySQL Server and create a database:

```sql
CREATE DATABASE smartspend;
```

Create a `backend/.env` file with your own local credentials:

```env
SECRET_KEY=replace_with_a_django_secret_key
DB_NAME=smartspend
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
```

**Never commit the `.env` file or publish database passwords or secret keys.**

### 5. Apply migrations and seed categories

Run these commands from the `backend` directory:

```bash
python manage.py migrate
python manage.py seed_categories
```

### 6. Start the backend

```bash
python manage.py runserver
```

The backend runs at `http://127.0.0.1:8000/`. Keep this terminal running.

### 7. Start the frontend

1. Open the `frontend` folder in VS Code.
2. Open `frontend/index.html`.
3. Right-click and select **Open with Live Server**.
4. The frontend should open at `http://127.0.0.1:5500/`.

Keep Live Server running. The frontend API configuration points to `http://127.0.0.1:8000`.

### 8. Use SmartSpend

1. Select **Create an account** from the login page.
2. Register with a username, email address, and password.
3. Sign in.
4. Add income and expense transactions.
5. Create monthly budgets.
6. Review your dashboard and analytics.

## Notes

- Ensure MySQL is running and the database settings in `backend/.env` are correct.
- The backend CORS configuration allows `http://127.0.0.1:5500` and `http://localhost:5500`. If you use another frontend port, update the CORS configuration.
- Development settings such as `DEBUG=True` must be changed and secured before production deployment.
- Do not upload virtual environments, local database files, `.env` files, or credentials to GitHub.


