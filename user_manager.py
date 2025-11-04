import json
import os
import hashlib
from datetime import datetime


class UserManager:
    
    def __init__(self, users_file="data/users.json"):
        self.users_file = users_file
        self.users = []
        self.load_users()
    
    def load_users(self):
        try:
            if os.path.exists(self.users_file):
                with open(self.users_file, 'r') as f:
                    self.users = json.load(f)
            else:
                self.users = []
        except Exception as e:
            print(f"Error loading users: {e}")
            self.users = []
    
    def save_users(self):
        try:
            os.makedirs(os.path.dirname(self.users_file), exist_ok=True)
            with open(self.users_file, 'w') as f:
                json.dump(self.users, f, indent=4)
            return True
        except Exception as e:
            print(f"Error saving users: {e}")
            return False
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def generate_user_id(self):
        if not self.users:
            return "USER001"
        last_id = self.users[-1]['user_id']
        num = int(last_id.replace('USER', '')) + 1
        return f"USER{num:03d}"
    
    def register(self, name, password):
        for user in self.users:
            if user['name'].lower() == name.lower():
                return False, "Username already exists!"
        
        user_id = self.generate_user_id()
        new_user = {
            'user_id': user_id,
            'name': name,
            'password': self.hash_password(password),
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'currency': 'USD'
        }
        
        self.users.append(new_user)
        if self.save_users():
            return True, user_id
        return False, "Error saving user data"
    
    def login(self, name, password):
        hashed_password = self.hash_password(password)
        for user in self.users:
            if user['name'].lower() == name.lower() and user['password'] == hashed_password:
                return True, user
        return False, None
    
    def get_user_by_id(self, user_id):
        for user in self.users:
            if user['user_id'] == user_id:
                return user
        return None
    
    def change_password(self, user_id, old_password, new_password):
        user = self.get_user_by_id(user_id)
        if not user:
            return False, "User not found"
        
        if user['password'] != self.hash_password(old_password):
            return False, "Incorrect old password"
        
        user['password'] = self.hash_password(new_password)
        if self.save_users():
            return True, "Password changed successfully"
        return False, "Error saving changes"
