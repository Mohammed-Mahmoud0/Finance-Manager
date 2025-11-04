from datetime import datetime
from calendar import month_name
from ui_helper import format_currency, display_table, print_info


class ReportGenerator:
    
    def __init__(self, transaction_manager):
        self.tm = transaction_manager
    
    def generate_dashboard(self, user_id):
        transactions = self.tm.get_user_transactions(user_id)
        
        if not transactions:
            print_info("No transactions found. Start by adding some income or expenses!")
            return
        
        total_income = self.tm.calculate_total(user_id, 'income')
        total_expense = self.tm.calculate_total(user_id, 'expense')
        balance = total_income - total_expense
        
        print("╔" + "═" * 58 + "╗")
        print("║" + "FINANCIAL DASHBOARD".center(58) + "║")
        print("╚" + "═" * 58 + "╝")
        print()
        print(f"📊 Total Income:      {format_currency(total_income).rjust(20)}")
        print(f"💸 Total Expenses:    {format_currency(total_expense).rjust(20)}")
        print("   " + "-" * 48)
        if balance >= 0:
            print(f"💰 Net Balance:       {format_currency(balance).rjust(20)} ✅")
        else:
            print(f"⚠️  Net Balance:       {format_currency(balance).rjust(20)} ⚠️")
        print()
        print(f"📝 Total Transactions: {len(transactions)}")
        print(f"📈 Income Count:       {len(self.tm.get_transactions_by_type(user_id, 'income'))}")
        print(f"📉 Expense Count:      {len(self.tm.get_transactions_by_type(user_id, 'expense'))}")
    
    def generate_monthly_report(self, user_id, year, month):
        start_date = f"{year}-{month:02d}-01"
        
        if month == 12:
            end_date = f"{year}-12-31"
        else:
            end_date = f"{year}-{month+1:02d}-01"
        
        transactions = self.tm.get_transactions_by_date_range(user_id, start_date, end_date)
        
        if not transactions:
            print_info(f"No transactions found for {month_name[month]} {year}")
            return
        
        income = sum(t['amount'] for t in transactions if t['type'] == 'income')
        expense = sum(t['amount'] for t in transactions if t['type'] == 'expense')
        
        print(f"\n{'='*60}")
        print(f"📅 Monthly Report - {month_name[month]} {year}".center(60))
        print(f"{'='*60}\n")
        print(f"Total Income:  {format_currency(income)}")
        print(f"Total Expense: {format_currency(expense)}")
        print(f"Net:           {format_currency(income - expense)}")
        print(f"\nTransactions:  {len(transactions)}")
    
    def generate_category_breakdown(self, user_id, trans_type):
        totals = self.tm.get_category_totals(user_id, trans_type)
        
        if not totals:
            print_info(f"No {trans_type} transactions found")
            return
        
        sorted_categories = sorted(totals.items(), key=lambda x: x[1], reverse=True)
        
        total = sum(totals.values())
        
        print(f"\n{'='*60}")
        print(f"📊 {trans_type.upper()} BY CATEGORY".center(60))
        print(f"{'='*60}\n")
        
        for category, amount in sorted_categories:
            percentage = (amount / total) * 100
            bar_length = int(percentage / 2)
            bar = "█" * bar_length
            print(f"{category:20} {format_currency(amount):>15} {bar} {percentage:5.1f}%")
        
        print(f"\n{'Total:':20} {format_currency(total):>15}")
    
    def generate_income_vs_expense(self, user_id):
        income_total = self.tm.calculate_total(user_id, 'income')
        expense_total = self.tm.calculate_total(user_id, 'expense')
        
        if income_total == 0 and expense_total == 0:
            print_info("No transactions found")
            return
        
        total = income_total + expense_total
        income_percent = (income_total / total * 100) if total > 0 else 0
        expense_percent = (expense_total / total * 100) if total > 0 else 0
        
        print(f"\n{'='*60}")
        print("💹 INCOME VS EXPENSE ANALYSIS".center(60))
        print(f"{'='*60}\n")
        
        income_bar_length = int(income_percent / 2)
        income_bar = "█" * income_bar_length
        print(f"📈 Income:   {format_currency(income_total):>15} {income_bar} {income_percent:.1f}%")
        
        expense_bar_length = int(expense_percent / 2)
        expense_bar = "█" * expense_bar_length
        print(f"📉 Expense:  {format_currency(expense_total):>15} {expense_bar} {expense_percent:.1f}%")
        
        savings_rate = ((income_total - expense_total) / income_total * 100) if income_total > 0 else 0
        print(f"\n💰 Savings Rate: {savings_rate:.1f}%")
        
        if savings_rate > 20:
            print("   Status: Excellent! 🌟")
        elif savings_rate > 10:
            print("   Status: Good 👍")
        elif savings_rate > 0:
            print("   Status: Needs Improvement 📊")
        else:
            print("   Status: Warning - Spending more than earning! ⚠️")
