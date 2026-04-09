# Finance AI

A web-based intelligent personal finance management application that helps track user expenses, categorizes them automatically using AI, and provides visual insights.

## Features

- **User Authentication**: Secure user registration and login using `bcrypt` for password hashing and `sqlite3` for storage.
- **Smart Transactions**: Add expenses with a date, description, and amount.
- **AI Categorization**: Uses a Scikit-Learn Logistic Regression model (with TF-IDF vectorizer) to automatically classify expenses into relevant categories (e.g., Food, Transport, Fuel, Bills) based strictly on their description.
- **Data Visualization Dashboard**: Dynamically generated charts with `matplotlib`, featuring a sleek dark-mode design:
  - **Pie Charts**: Visualize spending limits by category.
  - **Line Charts**: Track month-to-month expenses to identify spending trends.
- **Monthly Budget Insights**: A dedicated feature to filter and view total spending for specific months.
- **Actionable Insights**: Instant feedback and warnings if spending across a single category exceeds 50% of the total budget.

## Technology Stack

- **Backend**: Python, Flask
- **Database**: SQLite
- **Machine Learning**: Scikit-Learn (`TfidfVectorizer`, `LogisticRegression`)
- **Visualizations**: Matplotlib
- **Security**: bcrypt
- **Frontend**: HTML / CSS (Jinja Templates)

## Getting Started

### Prerequisites

Ensure you have Python 3.x installed on your system. 

### Installation

1. **Clone the repository** (if applicable) or navigate to the project directory:
   ```bash
   cd finance_ai
   ```

2. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the Database**:
   ```bash
   python init_db.py
   ```
   *(Ensure your `database.db` and the corresponding tables `users` and `transactions` are set up. Or simply run any database initialization script you might have).*

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Access the application**: 
   Open your browser and navigate to `http://127.0.0.1:5000/`.

## Folder Structure

```
finance_ai/
│
├── app.py                   # Main Flask application with API routes
├── init_db.py               # Database initialization script
├── clear_users.py           # Utility to clear user data
├── user.py                  # Utility to view registered users
├── requirements.txt         # Project dependencies
├── database.db              # SQLite Database
│
├── utils/
│   └── ai_model.py          # ML backend for text categorization
│
├── static/
│   ├── style.css            # UI styling
│   ├── pie_chart.png        # Auto-generated pie visualization
│   └── line_chart.png       # Auto-generated trend visualization
│
└── templates/
    ├── index.html           # Home page with transaction history
    ├── login.html           # User login interface
    ├── signup.html          # User registration interface
    └── dashboard.html       # Visual dashboard and monthly totals
```

## Security Note
This project uses basic hardcoded session keys (`"your_secret_key"`) for demonstration. Remember to replace this with securely generated random tokens initialized in environment variables before using in production.
