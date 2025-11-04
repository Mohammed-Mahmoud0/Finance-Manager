# Personal Finance Manager

A console-based Python application for tracking income and expenses.

## Features

### Core Functionality
- ✅ User Management (Register, Login, Profile, Change Password)
- ✅ Transaction Management (Add Income/Expense, View, Edit, Delete)
- ✅ Financial Reports (Dashboard, Monthly Report, Category Breakdown)
- ✅ Search & Filter (By Date, Category, Amount Range)
- ✅ Data Persistence (JSON file storage)

## Project Structure

```
FinanceManager/
│
├── main.py                    # Main application entry point
├── user_manager.py            # User authentication and management
├── transaction_manager.py     # Transaction CRUD operations
├── reports.py                 # Report generation and analytics
├── ui_helper.py              # UI utility functions
├── data/                     # Data storage directory
│   ├── users.json            # User data
│   └── transactions.json     # Transaction data
└── backups/                  # Backup directory
```

## How to Run

1. Make sure you have Python 3.6+ installed
2. Navigate to the project directory
3. Run the application:
   ```
   python main.py
   ```

## Usage Guide

### Getting Started
1. **Register**: Create a new user account with username and password
2. **Login**: Login with your credentials
3. **Add Transactions**: Start adding income and expenses
4. **View Reports**: Check your financial dashboard

### Transaction Categories

**Income Categories:**
- Salary
- Business
- Investments
- Gifts
- Other Income

**Expense Categories:**
- Food
- Transport
- Shopping
- Bills
- Entertainment
- Health
- Education
- Other Expense

### Date Format
Always use `YYYY-MM-DD` format for dates (e.g., 2025-11-04)

## Features Overview

### User Management
- Secure password hashing
- Multi-user support
- Profile viewing
- Password change

### Transactions
- Add income with category and description
- Add expenses with payment method
- View all transactions in table format
- Edit existing transactions
- Delete transactions with confirmation

### Reports
- **Dashboard**: Overall financial summary with income, expenses, and balance
- **Monthly Report**: View transactions for specific month
- **Category Breakdown**: Visual breakdown of spending by category
- **Income vs Expense**: Comparison with savings rate calculation

### Search & Filter
- Search by date range
- Filter by category
- Filter by amount range
- View income-only or expense-only transactions

### Settings
- View available categories
- Backup data to timestamped files
- Check data file status
- Access help documentation

## Data Storage

All data is stored in JSON format in the `data/` directory:
- `users.json`: User accounts and credentials
- `transactions.json`: All financial transactions

Data is automatically saved after each operation.

## Backup

Use the backup feature in Settings menu to create timestamped backups of your data.
Backups are stored in the `backups/` directory.

## Tips

- 💡 Login is required to access most features
- 💡 Transaction IDs are auto-generated (TXN001, TXN002, etc.)
- 💡 All amounts should be positive numbers
- 💡 Regular backups are recommended
- 💡 Use descriptive transaction descriptions for better tracking

## Requirements

- Python 3.6 or higher
- No external dependencies required (uses only standard library)

## Security

- Passwords are hashed using SHA-256
- Each user's data is isolated by user ID
- Users can only view and modify their own transactions

**Version**: 1.0  
**Last Updated**: November 2025
