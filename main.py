
import sys
import os
from datetime import datetime
from user_manager import UserManager
from transaction_manager import TransactionManager
from reports import ReportGenerator
from ui_helper import (
    clear_screen, print_header, press_enter_to_continue,
    print_success, print_error, print_warning, print_info,
    get_valid_input, get_date_input, display_table,
    format_currency, confirm_action
)

user_manager = UserManager()
transaction_manager = TransactionManager()
report_generator = ReportGenerator(transaction_manager)

current_user = None


def display_main_menu():
    print_header("💰 PERSONAL FINANCE MANAGER")
    print("1. User Management")
    print("2. Transaction Management")
    print("3. Reports & Dashboard")
    print("4. Search & Filter")
    print("5. Settings")
    print("6. Exit")
    print("-" * 60)


def display_user_menu():
    print_header("👤 USER MANAGEMENT")
    print("1. Register New User")
    print("2. Login")
    print("3. View Profile")
    print("4. Change Password")
    print("5. Back to Main Menu")
    print("-" * 60)


def display_transaction_menu():
    print_header("💳 TRANSACTION MANAGEMENT")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View All Transactions")
    print("4. Edit Transaction")
    print("5. Delete Transaction")
    print("6. Back to Main Menu")
    print("-" * 60)


def display_reports_menu():
    print_header("📊 REPORTS & DASHBOARD")
    print("1. Dashboard Summary")
    print("2. Monthly Report")
    print("3. Category Breakdown")
    print("4. Income vs Expense Report")
    print("5. Back to Main Menu")
    print("-" * 60)


def display_search_menu():
    print_header("🔍 SEARCH & FILTER")
    print("1. Search by Date Range")
    print("2. Filter by Category")
    print("3. Filter by Amount Range")
    print("4. View Income Only")
    print("5. View Expenses Only")
    print("6. Back to Main Menu")
    print("-" * 60)


def display_settings_menu():
    print_header("⚙️ SETTINGS")
    print("1. Manage Categories")
    print("2. Data Backup")
    print("3. Load Data")
    print("4. Help")
    print("5. Back to Main Menu")
    print("-" * 60)


def register_user():
    global current_user
    print_header("REGISTER NEW USER")
    
    print("Create your account")
    print("-" * 60)
    
    name = input("\nEnter username: ").strip()
    if not name:
        print_error("Username cannot be empty!")
        press_enter_to_continue()
        return
    
    password = input("Enter password: ").strip()
    if not password:
        print_error("Password cannot be empty!")
        press_enter_to_continue()
        return
    
    confirm_password = input("Confirm password: ").strip()
    if password != confirm_password:
        print_error("Passwords do not match!")
        press_enter_to_continue()
        return
    
    success, result = user_manager.register(name, password)
    if success:
        print_success(f"Registration successful! Your User ID: {result}")
        print_info("You can now login with your credentials")
    else:
        print_error(result)
    
    press_enter_to_continue()


def login_user():
    global current_user
    print_header("LOGIN")
    
    if current_user:
        print_warning("You are already logged in!")
        print(f"Current user: {current_user['name']}")
        press_enter_to_continue()
        return
    
    print("Enter your credentials")
    print("-" * 60)
    
    name = input("\nUsername: ").strip()
    password = input("Password: ").strip()
    
    success, user = user_manager.login(name, password)
    if success:
        current_user = user
        print_success(f"Welcome back, {user['name']}!")
    else:
        print_error("Invalid username or password!")
    
    press_enter_to_continue()


def view_profile():
    print_header("USER PROFILE")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    print(f"👤 Username:     {current_user['name']}")
    print(f"🆔 User ID:      {current_user['user_id']}")
    print(f"📅 Member Since: {current_user['created_at']}")
    print(f"💱 Currency:     {current_user['currency']}")
    
    transactions = transaction_manager.get_user_transactions(current_user['user_id'])
    print(f"\n📊 Transaction Statistics:")
    print(f"   Total Transactions: {len(transactions)}")
    print(f"   Income Entries:     {len(transaction_manager.get_transactions_by_type(current_user['user_id'], 'income'))}")
    print(f"   Expense Entries:    {len(transaction_manager.get_transactions_by_type(current_user['user_id'], 'expense'))}")
    
    press_enter_to_continue()


def change_password():
    print_header("CHANGE PASSWORD")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    print("Update your password")
    print("-" * 60)
    
    old_password = input("\nEnter old password: ").strip()
    new_password = input("Enter new password: ").strip()
    confirm_password = input("Confirm new password: ").strip()
    
    if new_password != confirm_password:
        print_error("New passwords do not match!")
        press_enter_to_continue()
        return
    
    success, message = user_manager.change_password(current_user['user_id'], old_password, new_password)
    if success:
        print_success(message)
    else:
        print_error(message)
    
    press_enter_to_continue()


def add_income():
    print_header("ADD INCOME")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    print("Enter income details")
    print("-" * 60)
    
    print("\nIncome Categories:")
    for i, cat in enumerate(transaction_manager.categories['income'], 1):
        print(f"{i}. {cat}")
    
    cat_choice = get_valid_input("\nSelect category (1-{}): ".format(
        len(transaction_manager.categories['income'])), int, 1, 
        len(transaction_manager.categories['income']))
    
    if cat_choice is None:
        return
    
    category = transaction_manager.categories['income'][cat_choice - 1]
    
    amount = get_valid_input("Enter amount: $", float, 0.01)
    if amount is None:
        return
    
    description = input("Enter description: ").strip()
    if not description:
        description = f"Income from {category}"
    
    payment_method = input("Payment method (Cash/Bank/Card): ").strip() or "Bank"
    
    date = get_date_input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    
    success, result = transaction_manager.add_transaction(
        current_user['user_id'], 'income', amount, category, 
        description, payment_method, date
    )
    
    if success:
        print_success(f"Income added successfully! Transaction ID: {result}")
    else:
        print_error(f"Error: {result}")
    
    press_enter_to_continue()


def add_expense():
    print_header("ADD EXPENSE")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    print("Enter expense details")
    print("-" * 60)
    
    print("\nExpense Categories:")
    for i, cat in enumerate(transaction_manager.categories['expense'], 1):
        print(f"{i}. {cat}")
    
    cat_choice = get_valid_input("\nSelect category (1-{}): ".format(
        len(transaction_manager.categories['expense'])), int, 1, 
        len(transaction_manager.categories['expense']))
    
    if cat_choice is None:
        return
    
    category = transaction_manager.categories['expense'][cat_choice - 1]
    
    amount = get_valid_input("Enter amount: $", float, 0.01)
    if amount is None:
        return
    
    description = input("Enter description: ").strip()
    if not description:
        description = f"Expense for {category}"
    
    payment_method = input("Payment method (Cash/Bank/Card): ").strip() or "Cash"
    
    date = get_date_input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    
    success, result = transaction_manager.add_transaction(
        current_user['user_id'], 'expense', amount, category, 
        description, payment_method, date
    )
    
    if success:
        print_success(f"Expense added successfully! Transaction ID: {result}")
    else:
        print_error(f"Error: {result}")
    
    press_enter_to_continue()


def view_transactions():
    print_header("ALL TRANSACTIONS")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    transactions = transaction_manager.get_user_transactions(current_user['user_id'])
    
    if not transactions:
        print_info("No transactions found. Start by adding some income or expenses!")
        press_enter_to_continue()
        return
    
    headers = ["ID", "Date", "Type", "Category", "Amount", "Description"]
    rows = []
    
    for t in sorted(transactions, key=lambda x: x['date'], reverse=True):
        trans_type = "📈 Income" if t['type'] == 'income' else "📉 Expense"
        amount = format_currency(t['amount'])
        rows.append([
            t['transaction_id'],
            t['date'],
            trans_type,
            t['category'],
            amount,
            t['description'][:30]
        ])
    
    display_table(headers, rows)
    print(f"\nTotal Transactions: {len(transactions)}")
    
    press_enter_to_continue()


def edit_transaction():
    print_header("EDIT TRANSACTION")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    transaction_id = input("\nEnter Transaction ID to edit: ").strip()
    
    transaction = transaction_manager.get_transaction_by_id(transaction_id)
    if not transaction:
        print_error("Transaction not found!")
        press_enter_to_continue()
        return
    
    if transaction['user_id'] != current_user['user_id']:
        print_error("You don't have permission to edit this transaction!")
        press_enter_to_continue()
        return
    
    print("\nCurrent Transaction Details:")
    print(f"Type:           {transaction['type']}")
    print(f"Amount:         {format_currency(transaction['amount'])}")
    print(f"Category:       {transaction['category']}")
    print(f"Description:    {transaction['description']}")
    print(f"Payment Method: {transaction['payment_method']}")
    print(f"Date:           {transaction['date']}")
    
    print("\n" + "-" * 60)
    print("Leave blank to keep current value")
    print("-" * 60)
    
    amount_str = input(f"\nNew amount (current: {transaction['amount']}): ").strip()
    amount = float(amount_str) if amount_str else None
    
    description = input(f"New description (current: {transaction['description']}): ").strip()
    description = description if description else None
    
    payment_method = input(f"New payment method (current: {transaction['payment_method']}): ").strip()
    payment_method = payment_method if payment_method else None
    
    date_str = input(f"New date (current: {transaction['date']}): ").strip()
    date = date_str if date_str else None
    
    success, message = transaction_manager.update_transaction(
        transaction_id, amount, None, description, payment_method, date
    )
    
    if success:
        print_success(message)
    else:
        print_error(message)
    
    press_enter_to_continue()


def delete_transaction():
    print_header("DELETE TRANSACTION")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    transaction_id = input("\nEnter Transaction ID to delete: ").strip()
    
    transaction = transaction_manager.get_transaction_by_id(transaction_id)
    if not transaction:
        print_error("Transaction not found!")
        press_enter_to_continue()
        return
    
    if transaction['user_id'] != current_user['user_id']:
        print_error("You don't have permission to delete this transaction!")
        press_enter_to_continue()
        return
    
    print("\nTransaction Details:")
    print(f"Type:        {transaction['type']}")
    print(f"Amount:      {format_currency(transaction['amount'])}")
    print(f"Category:    {transaction['category']}")
    print(f"Description: {transaction['description']}")
    print(f"Date:        {transaction['date']}")
    
    if confirm_action("\n⚠️  Are you sure you want to delete this transaction?"):
        success, message = transaction_manager.delete_transaction(transaction_id)
        if success:
            print_success(message)
        else:
            print_error(message)
    else:
        print_info("Deletion cancelled")
    
    press_enter_to_continue()


def show_dashboard():
    print_header("DASHBOARD SUMMARY")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    report_generator.generate_dashboard(current_user['user_id'])
    press_enter_to_continue()


def monthly_report():
    print_header("MONTHLY REPORT")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    print("Enter report period")
    print("-" * 60)
    
    year = get_valid_input("\nEnter year (e.g., 2025): ", int, 2000, 2100)
    if year is None:
        return
    
    month = get_valid_input("Enter month (1-12): ", int, 1, 12)
    if month is None:
        return
    
    report_generator.generate_monthly_report(current_user['user_id'], year, month)
    press_enter_to_continue()


def category_breakdown():
    print_header("CATEGORY BREAKDOWN")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    print("Select type:")
    print("1. Income")
    print("2. Expense")
    
    choice = get_valid_input("\nEnter choice (1-2): ", int, 1, 2)
    if choice is None:
        return
    
    trans_type = 'income' if choice == 1 else 'expense'
    report_generator.generate_category_breakdown(current_user['user_id'], trans_type)
    press_enter_to_continue()


def income_vs_expense_report():
    print_header("INCOME VS EXPENSE")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    report_generator.generate_income_vs_expense(current_user['user_id'])
    press_enter_to_continue()


def search_by_date():
    print_header("SEARCH BY DATE RANGE")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    print("Enter date range")
    print("-" * 60)
    
    start_date = get_date_input("\nStart date (YYYY-MM-DD): ")
    end_date = get_date_input("End date (YYYY-MM-DD): ")
    
    transactions = transaction_manager.get_transactions_by_date_range(
        current_user['user_id'], start_date, end_date
    )
    
    if not transactions:
        print_info(f"No transactions found between {start_date} and {end_date}")
        press_enter_to_continue()
        return
    
    headers = ["ID", "Date", "Type", "Category", "Amount", "Description"]
    rows = []
    
    for t in sorted(transactions, key=lambda x: x['date']):
        trans_type = "📈 Income" if t['type'] == 'income' else "📉 Expense"
        rows.append([
            t['transaction_id'],
            t['date'],
            trans_type,
            t['category'],
            format_currency(t['amount']),
            t['description'][:30]
        ])
    
    display_table(headers, rows)
    print(f"\nFound {len(transactions)} transaction(s)")
    
    press_enter_to_continue()


def filter_by_category():
    print_header("FILTER BY CATEGORY")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    print("Select transaction type:")
    print("1. Income")
    print("2. Expense")
    
    type_choice = get_valid_input("\nEnter choice (1-2): ", int, 1, 2)
    if type_choice is None:
        return
    
    trans_type = 'income' if type_choice == 1 else 'expense'
    categories = transaction_manager.categories[trans_type]
    
    print(f"\n{trans_type.upper()} Categories:")
    for i, cat in enumerate(categories, 1):
        print(f"{i}. {cat}")
    
    cat_choice = get_valid_input(f"\nSelect category (1-{len(categories)}): ", int, 1, len(categories))
    if cat_choice is None:
        return
    
    category = categories[cat_choice - 1]
    
    transactions = transaction_manager.get_transactions_by_category(
        current_user['user_id'], category
    )
    
    if not transactions:
        print_info(f"No transactions found for category: {category}")
        press_enter_to_continue()
        return
    
    headers = ["ID", "Date", "Type", "Amount", "Description"]
    rows = []
    
    for t in sorted(transactions, key=lambda x: x['date'], reverse=True):
        rows.append([
            t['transaction_id'],
            t['date'],
            t['type'].capitalize(),
            format_currency(t['amount']),
            t['description'][:40]
        ])
    
    display_table(headers, rows)
    
    total = sum(t['amount'] for t in transactions)
    print(f"\nCategory: {category}")
    print(f"Total: {format_currency(total)}")
    print(f"Count: {len(transactions)} transaction(s)")
    
    press_enter_to_continue()


def filter_by_amount():
    print_header("FILTER BY AMOUNT RANGE")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    print("Enter amount range")
    print("-" * 60)
    
    min_amount = get_valid_input("\nMinimum amount: $", float, 0)
    if min_amount is None:
        return
    
    max_amount = get_valid_input("Maximum amount: $", float, min_amount)
    if max_amount is None:
        return
    
    transactions = transaction_manager.get_transactions_by_amount_range(
        current_user['user_id'], min_amount, max_amount
    )
    
    if not transactions:
        print_info(f"No transactions found between ${min_amount} and ${max_amount}")
        press_enter_to_continue()
        return
    
    headers = ["ID", "Date", "Type", "Category", "Amount", "Description"]
    rows = []
    
    for t in sorted(transactions, key=lambda x: x['amount'], reverse=True):
        trans_type = "📈 Income" if t['type'] == 'income' else "📉 Expense"
        rows.append([
            t['transaction_id'],
            t['date'],
            trans_type,
            t['category'],
            format_currency(t['amount']),
            t['description'][:30]
        ])
    
    display_table(headers, rows)
    print(f"\nFound {len(transactions)} transaction(s)")
    
    press_enter_to_continue()


def view_income_only():
    print_header("INCOME TRANSACTIONS")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    transactions = transaction_manager.get_transactions_by_type(current_user['user_id'], 'income')
    
    if not transactions:
        print_info("No income transactions found")
        press_enter_to_continue()
        return
    
    headers = ["ID", "Date", "Category", "Amount", "Description"]
    rows = []
    
    for t in sorted(transactions, key=lambda x: x['date'], reverse=True):
        rows.append([
            t['transaction_id'],
            t['date'],
            t['category'],
            format_currency(t['amount']),
            t['description'][:40]
        ])
    
    display_table(headers, rows)
    
    total = sum(t['amount'] for t in transactions)
    print(f"\nTotal Income: {format_currency(total)}")
    print(f"Count: {len(transactions)} transaction(s)")
    
    press_enter_to_continue()


def view_expenses_only():
    print_header("EXPENSE TRANSACTIONS")
    
    if not current_user:
        print_warning("Please login first!")
        press_enter_to_continue()
        return
    
    transactions = transaction_manager.get_transactions_by_type(current_user['user_id'], 'expense')
    
    if not transactions:
        print_info("No expense transactions found")
        press_enter_to_continue()
        return
    
    headers = ["ID", "Date", "Category", "Amount", "Description"]
    rows = []
    
    for t in sorted(transactions, key=lambda x: x['date'], reverse=True):
        rows.append([
            t['transaction_id'],
            t['date'],
            t['category'],
            format_currency(t['amount']),
            t['description'][:40]
        ])
    
    display_table(headers, rows)
    
    total = sum(t['amount'] for t in transactions)
    print(f"\nTotal Expenses: {format_currency(total)}")
    print(f"Count: {len(transactions)} transaction(s)")
    
    press_enter_to_continue()


def manage_categories():
    print_header("MANAGE CATEGORIES")
    
    print("📂 INCOME CATEGORIES:")
    for i, cat in enumerate(transaction_manager.categories['income'], 1):
        print(f"   {i}. {cat}")
    
    print("\n📂 EXPENSE CATEGORIES:")
    for i, cat in enumerate(transaction_manager.categories['expense'], 1):
        print(f"   {i}. {cat}")
    
    print("\n💡 Note: Category management is currently view-only")
    print("   Custom categories can be added in future updates")
    
    press_enter_to_continue()


def backup_data():
    print_header("DATA BACKUP")
    
    print("Creating backup of your data...")
    print("-" * 60)
    
    try:
        import shutil
        from datetime import datetime
        
        backup_dir = "backups"
        os.makedirs(backup_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        if os.path.exists("data/users.json"):
            shutil.copy("data/users.json", f"{backup_dir}/users_{timestamp}.json")
            print_success("✓ Users data backed up")
        
        if os.path.exists("data/transactions.json"):
            shutil.copy("data/transactions.json", f"{backup_dir}/transactions_{timestamp}.json")
            print_success("✓ Transactions data backed up")
        
        print(f"\n📦 Backup saved to: {backup_dir}/")
        print(f"   Timestamp: {timestamp}")
        
    except Exception as e:
        print_error(f"Backup failed: {e}")
    
    press_enter_to_continue()


def load_data():
    print_header("LOAD DATA")
    
    print("Current data files status:")
    print("-" * 60)
    
    if os.path.exists("data/users.json"):
        print_success("✓ Users data: Loaded")
        print(f"  Total users: {len(user_manager.users)}")
    else:
        print_warning("✗ Users data: No file found")
    
    if os.path.exists("data/transactions.json"):
        print_success("✓ Transactions data: Loaded")
        print(f"  Total transactions: {len(transaction_manager.transactions)}")
    else:
        print_warning("✗ Transactions data: No file found")
    
    print("\n💡 Data is automatically loaded on startup")
    print("   and saved after each operation")
    
    press_enter_to_continue()


def show_help():
    print_header("HELP")
    print("Personal Finance Manager - Help Guide")
    print("-" * 60)
    print("\n📖 How to use this application:")
    print("\n1. First, register a new user or login")
    print("2. Add your income and expense transactions")
    print("3. View reports to see your financial summary")
    print("4. Use search/filter to find specific transactions")
    print("\n💡 Tips:")
    print("- Always enter valid dates in YYYY-MM-DD format")
    print("- Categories help organize your transactions")
    print("- Regular backups keep your data safe")
    print("- Use the dashboard to get a quick overview")
    print("\n📊 Available Reports:")
    print("- Dashboard: Overall financial summary")
    print("- Monthly Report: Income/expenses for specific month")
    print("- Category Breakdown: Spending by category")
    print("- Income vs Expense: Comparison and savings rate")
    print("\n🔍 Search Options:")
    print("- Date Range: Find transactions in a period")
    print("- Category: View all transactions in a category")
    print("- Amount Range: Filter by transaction amount")
    press_enter_to_continue()


def user_management_handler():
    while True:
        display_user_menu()
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == '1':
            register_user()
        elif choice == '2':
            login_user()
        elif choice == '3':
            view_profile()
        elif choice == '4':
            change_password()
        elif choice == '5':
            break
        else:
            print("❌ Invalid choice! Please enter 1-5.")
            press_enter_to_continue()


def transaction_management_handler():
    while True:
        display_transaction_menu()
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            add_income()
        elif choice == '2':
            add_expense()
        elif choice == '3':
            view_transactions()
        elif choice == '4':
            edit_transaction()
        elif choice == '5':
            delete_transaction()
        elif choice == '6':
            break
        else:
            print("❌ Invalid choice! Please enter 1-6.")
            press_enter_to_continue()


def reports_handler():
    while True:
        display_reports_menu()
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == '1':
            show_dashboard()
        elif choice == '2':
            monthly_report()
        elif choice == '3':
            category_breakdown()
        elif choice == '4':
            income_vs_expense_report()
        elif choice == '5':
            break
        else:
            print("❌ Invalid choice! Please enter 1-5.")
            press_enter_to_continue()


def search_filter_handler():
    while True:
        display_search_menu()
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            search_by_date()
        elif choice == '2':
            filter_by_category()
        elif choice == '3':
            filter_by_amount()
        elif choice == '4':
            view_income_only()
        elif choice == '5':
            view_expenses_only()
        elif choice == '6':
            break
        else:
            print("❌ Invalid choice! Please enter 1-6.")
            press_enter_to_continue()


def settings_handler():
    while True:
        display_settings_menu()
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == '1':
            manage_categories()
        elif choice == '2':
            backup_data()
        elif choice == '3':
            load_data()
        elif choice == '4':
            show_help()
        elif choice == '5':
            break
        else:
            print("❌ Invalid choice! Please enter 1-5.")
            press_enter_to_continue()


def main():
    print_header("WELCOME")
    print("Welcome to Personal Finance Manager!")
    print("\nThis application helps you track your income and expenses.")
    press_enter_to_continue()
    
    while True:
        display_main_menu()
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            user_management_handler()
        elif choice == '2':
            transaction_management_handler()
        elif choice == '3':
            reports_handler()
        elif choice == '4':
            search_filter_handler()
        elif choice == '5':
            settings_handler()
        elif choice == '6':
            print_header("GOODBYE")
            print("Thank you for using Personal Finance Manager!")
            print("Your data has been saved. See you next time! 👋")
            sys.exit(0)
        else:
            print("❌ Invalid choice! Please enter 1-6.")
            press_enter_to_continue()


if __name__ == "__main__":
    main()
