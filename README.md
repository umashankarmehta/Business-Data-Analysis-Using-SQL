# Week 3 — Business Data Analysis Using SQL

A beginner-friendly business analytics project using MySQL, SQL, Python, Pandas and VS Code.

## What this project does
- Creates a MySQL database and business tables.
- Loads sample customers, products and orders from CSV files.
- Runs SQL analysis for revenue, monthly trends, top customers, products and categories.
- Exports query results to CSV and charts to PNG.

## 1. Requirements
- Python 3.10+
- MySQL Server 8.0+ and MySQL Workbench (optional)
- VS Code
- Git (for GitHub submission)

## 2. Open the project
Open this folder in VS Code:
`week3_business_sql_analysis`

## 3. Create and activate a virtual environment (Windows PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```
If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 4. Install dependencies
```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 5. Configure MySQL
1. Start the MySQL server.
2. Open `.env`.
3. Set `DB_USER` and `DB_PASSWORD` to your MySQL credentials.
4. Keep `DB_HOST=localhost` and `DB_PORT=3306` unless your installation uses different values.
5. The database `business_analysis` is created automatically by the setup script.

Never upload `.env` to GitHub. It is excluded by `.gitignore`.

## 6. Create tables and load CSV data
From the project root:
```powershell
python src/setup_database.py
```
This creates the database and tables, then imports the CSV files. It uses `INSERT ... ON DUPLICATE KEY UPDATE`, so rerunning it does not create duplicate records for the same IDs.

## 7. Run SQL analysis
Open `sql/analysis_queries.sql` in MySQL Workbench and execute the queries after setup. Alternatively, generate reports using:
```powershell
python src/export_reports.py
```

## 8. Check output
Generated files appear in `reports/`:
- `sales_by_month.csv`
- `sales_by_category.csv`
- `top_customers.csv`
- `top_products.csv`
- `sales_by_region.csv`
- `monthly_sales.png`

## 9. Suggested execution order
1. Activate `.venv`
2. `pip install -r requirements.txt`
3. Update `.env`
4. `python src/setup_database.py`
5. `python src/export_reports.py`

## Troubleshooting
**`ModuleNotFoundError: No module named 'dotenv'`**
```powershell
python -m pip install python-dotenv
```

**`ModuleNotFoundError: No module named 'mysql'`**
```powershell
python -m pip install mysql-connector-python
```

**`Access denied for user`**  
Check `DB_USER` and `DB_PASSWORD` in `.env`.

**`Can't connect to MySQL server`**  
Make sure the MySQL service is running and the host/port are correct.

**Wrong Python environment**  
Activate `.venv`, then use `python -m pip install -r requirements.txt` and run scripts from the same terminal.

## GitHub
```powershell
git init
git add .
git status
```
Confirm `.env` is NOT listed, then:
```powershell
git commit -m "Complete Week 3 business SQL analysis project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/week3_business_sql_analysis.git
git push -u origin main
```
Replace the remote URL with your own GitHub repository URL.
