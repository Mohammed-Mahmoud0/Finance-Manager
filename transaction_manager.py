import json
import os
from datetime import datetime
from decimal import Decimal


class TransactionManager:
    
    def __init__(self, transactions_file="data/transactions.json"):
        self.transactions_file = transactions_file
        self.transactions = []
        self.categories = {
            'income': ['Salary', 'Business', 'Investments', 'Gifts', 'Other Income'],
            'expense': ['Food', 'Transport', 'Shopping', 'Bills', 'Entertainment', 
                       'Health', 'Education', 'Other Expense']
        }
        self.load_transactions()
    
    def load_transactions(self):
        try:
            if os.path.exists(self.transactions_file):
                with open(self.transactions_file, 'r') as f:
                    self.transactions = json.load(f)
            else:
                self.transactions = []
        except Exception as e:
            print(f"Error loading transactions: {e}")
            self.transactions = []
    
    def save_transactions(self):
        try:
            os.makedirs(os.path.dirname(self.transactions_file), exist_ok=True)
            with open(self.transactions_file, 'w') as f:
                json.dump(self.transactions, f, indent=4)
            return True
        except Exception as e:
            print(f"Error saving transactions: {e}")
            return False
    
    def generate_transaction_id(self):
        if not self.transactions:
            return "TXN001"
        last_id = self.transactions[-1]['transaction_id']
        num = int(last_id.replace('TXN', '')) + 1
        return f"TXN{num:03d}"
    
    def add_transaction(self, user_id, trans_type, amount, category, description, payment_method, date=None):
        try:
            transaction_id = self.generate_transaction_id()
            if date is None:
                date = datetime.now().strftime('%Y-%m-%d')
            
            new_transaction = {
                'transaction_id': transaction_id,
                'user_id': user_id,
                'type': trans_type,
                'amount': float(amount),
                'category': category,
                'date': date,
                'description': description,
                'payment_method': payment_method,
                'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            self.transactions.append(new_transaction)
            if self.save_transactions():
                return True, transaction_id
            return False, "Error saving transaction"
        except Exception as e:
            return False, str(e)
    
    def get_user_transactions(self, user_id):
        return [t for t in self.transactions if t['user_id'] == user_id]
    
    def get_transaction_by_id(self, transaction_id):
        for transaction in self.transactions:
            if transaction['transaction_id'] == transaction_id:
                return transaction
        return None
    
    def update_transaction(self, transaction_id, amount=None, category=None, 
                          description=None, payment_method=None, date=None):
        transaction = self.get_transaction_by_id(transaction_id)
        if not transaction:
            return False, "Transaction not found"
        
        if amount is not None:
            transaction['amount'] = float(amount)
        if category is not None:
            transaction['category'] = category
        if description is not None:
            transaction['description'] = description
        if payment_method is not None:
            transaction['payment_method'] = payment_method
        if date is not None:
            transaction['date'] = date
        
        if self.save_transactions():
            return True, "Transaction updated successfully"
        return False, "Error saving changes"
    
    def delete_transaction(self, transaction_id):
        for i, transaction in enumerate(self.transactions):
            if transaction['transaction_id'] == transaction_id:
                self.transactions.pop(i)
                if self.save_transactions():
                    return True, "Transaction deleted successfully"
                return False, "Error saving changes"
        return False, "Transaction not found"
    
    def get_transactions_by_type(self, user_id, trans_type):
        return [t for t in self.transactions 
                if t['user_id'] == user_id and t['type'] == trans_type]
    
    def get_transactions_by_date_range(self, user_id, start_date, end_date):
        return [t for t in self.transactions 
                if t['user_id'] == user_id and start_date <= t['date'] <= end_date]
    
    def get_transactions_by_category(self, user_id, category):
        return [t for t in self.transactions 
                if t['user_id'] == user_id and t['category'] == category]
    
    def get_transactions_by_amount_range(self, user_id, min_amount, max_amount):
        return [t for t in self.transactions 
                if t['user_id'] == user_id and min_amount <= t['amount'] <= max_amount]
    
    def calculate_total(self, user_id, trans_type=None):
        if trans_type:
            transactions = self.get_transactions_by_type(user_id, trans_type)
        else:
            transactions = self.get_user_transactions(user_id)
        
        return sum(t['amount'] for t in transactions)
    
    def get_category_totals(self, user_id, trans_type):
        transactions = self.get_transactions_by_type(user_id, trans_type)
        totals = {}
        for t in transactions:
            category = t['category']
            if category not in totals:
                totals[category] = 0
            totals[category] += t['amount']
        return totals
