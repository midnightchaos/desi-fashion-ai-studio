"""
Database handler for user authentication
"""
import sqlite3
import hashlib
import os
from datetime import datetime


class Database:
    def __init__(self, db_path="data/users.db"):
        self.db_path = db_path
        self._ensure_db_directory()
        self._init_database()
    
    def _ensure_db_directory(self):
        """Create database directory if it doesn't exist"""
        db_dir = os.path.dirname(self.db_path)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir)
    
    def _init_database(self):
        """Initialize database tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP
            )
        ''')
        
        # Portfolio images table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS portfolio_images (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                image_path TEXT NOT NULL,
                prompt TEXT,
                rating INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # Check if rating column exists (for existing databases)
        try:
            cursor.execute('ALTER TABLE portfolio_images ADD COLUMN rating INTEGER DEFAULT 0')
        except sqlite3.OperationalError:
            pass # Column already exists
        
        conn.commit()
        conn.close()
    
    def hash_password(self, password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def create_user(self, username, email, password):
        """Create a new user"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            password_hash = self.hash_password(password)
            
            cursor.execute(
                'INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)',
                (username, email, password_hash)
            )
            
            conn.commit()
            user_id = cursor.lastrowid
            conn.close()
            
            # Create user's portfolio directory
            self._create_user_portfolio_dir(user_id)
            
            return True, "User created successfully"
        except sqlite3.IntegrityError:
            return False, "Username or email already exists"
        except Exception as e:
            return False, f"Error creating user: {str(e)}"
    
    def verify_user(self, username, password):
        """Verify user credentials"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            password_hash = self.hash_password(password)
            
            cursor.execute(
                'SELECT id, username, email FROM users WHERE username = ? AND password_hash = ?',
                (username, password_hash)
            )
            
            user = cursor.fetchone()
            
            if user:
                # Update last login
                cursor.execute(
                    'UPDATE users SET last_login = ? WHERE id = ?',
                    (datetime.now(), user[0])
                )
                conn.commit()
                
                user_data = {
                    'id': user[0],
                    'username': user[1],
                    'email': user[2]
                }
                conn.close()
                return True, user_data
            else:
                conn.close()
                return False, None
        except Exception as e:
            return False, None
    
    def _create_user_portfolio_dir(self, user_id):
        """Create portfolio directory for user"""
        portfolio_dir = f"data/portfolios/user_{user_id}"
        os.makedirs(portfolio_dir, exist_ok=True)
    
    def get_user_portfolio_dir(self, user_id):
        """Get portfolio directory path for user"""
        return f"data/portfolios/user_{user_id}"
    
    def add_portfolio_image(self, user_id, image_path, prompt=""):
        """Add image to user's portfolio"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute(
                'INSERT INTO portfolio_images (user_id, image_path, prompt) VALUES (?, ?, ?)',
                (user_id, image_path, prompt)
            )
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error adding portfolio image: {e}")
            return False
    
    def get_portfolio_images(self, user_id):
        """Get all portfolio images for a user"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute(
                'SELECT id, image_path, prompt, rating, created_at FROM portfolio_images WHERE user_id = ? ORDER BY created_at DESC',
                (user_id,)
            )
            
            images = cursor.fetchall()
            conn.close()
            
            return [
                {
                    'id': img[0],
                    'path': img[1],
                    'prompt': img[2],
                    'rating': img[3],
                    'created_at': img[4]
                }
                for img in images
            ]
        except Exception as e:
            print(f"Error getting portfolio images: {e}")
            return []
    
    def update_portfolio_image_rating(self, image_id, rating):
        """Update rating for a portfolio image"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute(
                'UPDATE portfolio_images SET rating = ? WHERE id = ?',
                (rating, image_id)
            )
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating portfolio image rating: {e}")
            return False
            
    def delete_portfolio_image(self, image_id, user_id):
        """Delete an image from portfolio"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Get image path before deleting
            cursor.execute(
                'SELECT image_path FROM portfolio_images WHERE id = ? AND user_id = ?',
                (image_id, user_id)
            )
            result = cursor.fetchone()
            
            if result:
                image_path = result[0]
                
                # Delete from database
                cursor.execute(
                    'DELETE FROM portfolio_images WHERE id = ? AND user_id = ?',
                    (image_id, user_id)
                )
                conn.commit()
                
                # Delete file if exists
                if os.path.exists(image_path):
                    os.remove(image_path)
                
                conn.close()
                return True
            
            conn.close()
            return False
        except Exception as e:
            print(f"Error deleting portfolio image: {e}")
            return False
