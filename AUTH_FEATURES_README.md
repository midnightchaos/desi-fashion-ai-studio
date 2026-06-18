# Authentication & Portfolio Features

## Overview

This implementation adds comprehensive authentication features and a Pinterest-style portfolio panel to the FashionAI Studio application.

## Features Implemented

### 1. **User Authentication**
- **Login System**: Secure login with username and password
- **Registration**: New user registration with email validation
- **Session Management**: Maintains user session throughout app usage
- **Password Security**: SHA-256 hashed passwords stored securely

### 2. **Portfolio Panel**
- **Pinterest-Style Grid**: Images displayed in an attractive 2-column grid
- **Image Management**: View, save, and delete portfolio images
- **Metadata Storage**: Each image stores creation date and prompt
- **Full-Size Viewer**: Click any image to view full size
- **Auto-Refresh**: Portfolio updates automatically on login/logout

### 3. **Database System**
- **SQLite Database**: Lightweight, file-based database
- **User Management**: Stores user credentials and profile info
- **Image Tracking**: Links images to users with metadata
- **Automatic Setup**: Database and tables created automatically

## File Structure

```
src/
├── auth/
│   ├── __init__.py
│   ├── auth_manager.py      # Session management
│   └── database.py           # Database operations
├── ui/
│   ├── auth_dialog.py        # Login/Register dialogs
│   └── portfolio_panel.py    # Portfolio UI
└── main.py                   # Updated main window

data/
├── users.db                  # User database (auto-created)
└── portfolios/               # User portfolio images
    └── user_1/               # Individual user folders
        ├── image_20231227_120000.png
        └── image_20231227_120100.png
```

## How to Use

### For Users

1. **First Launch**
   - Login dialog appears automatically
   - Click "Register" to create new account
   - Enter username, email, and password
   - Account is created and you're logged in automatically

2. **Logging In**
   - Enter your username and password
   - Click "Login"
   - Your portfolio loads automatically

3. **Saving Images**
   - Generate an image using the canvas and controls
   - Click "💾 Save to Portfolio" button at bottom of results panel
   - Image is saved with current prompt to your portfolio

4. **Managing Portfolio**
   - View all saved images in left panel
   - Click any image to view full size
   - Click "Delete" to remove from portfolio
   - Click "↻" to refresh the portfolio

5. **Logging Out**
   - Click "Logout" button in top navigation bar
   - Portfolio is cleared from view
   - Login again to access your images

### For Developers

#### Database Schema

**Users Table:**
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP
)
```

**Portfolio Images Table:**
```sql
CREATE TABLE portfolio_images (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    image_path TEXT NOT NULL,
    prompt TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id)
)
```

#### Using the Auth System

```python
from src.auth.database import Database
from src.auth.auth_manager import AuthManager

# Initialize
db = Database()
auth = AuthManager()

# Register new user
success, message = db.create_user("username", "email@example.com", "password")

# Login
success, user_data = db.verify_user("username", "password")
if success:
    auth.login(user_data)

# Check login status
if auth.is_logged_in():
    user = auth.get_current_user()
    print(f"Logged in as: {user['username']}")

# Logout
auth.logout()
```

#### Adding Images to Portfolio

```python
# Add image to portfolio
user = auth.get_current_user()
db.add_portfolio_image(
    user_id=user['id'],
    image_path="/path/to/image.png",
    prompt="A beautiful dress"
)

# Get user's images
images = db.get_portfolio_images(user['id'])
for img in images:
    print(f"Image: {img['path']}, Prompt: {img['prompt']}")
```

## Security Considerations

1. **Password Hashing**: All passwords are hashed using SHA-256 before storage
2. **No Plain Text**: Passwords are never stored in plain text
3. **SQL Injection Protection**: Uses parameterized queries
4. **Session Management**: In-memory session handling

## Future Enhancements

Potential improvements for the authentication system:

1. **Password Reset**: Email-based password recovery
2. **Profile Pictures**: User avatar support
3. **Social Sharing**: Share portfolio images
4. **Collections**: Organize images into albums
5. **Search**: Search images by prompt or date
6. **Export**: Bulk export portfolio images
7. **OAuth**: Login with Google/Facebook
8. **2FA**: Two-factor authentication
9. **Cloud Sync**: Sync portfolio across devices
10. **Collaborative**: Share portfolios with other users

## Troubleshooting

### Database Issues

If you encounter database errors:

```python
# Reset database (WARNING: Deletes all data)
import os
if os.path.exists("data/users.db"):
    os.remove("data/users.db")
# Restart the application
```

### Portfolio Images Not Loading

1. Check that `data/portfolios/` directory exists
2. Verify image files have correct permissions
3. Check database for correct image paths:
   ```python
   import sqlite3
   conn = sqlite3.connect("data/users.db")
   cursor = conn.cursor()
   cursor.execute("SELECT * FROM portfolio_images")
   print(cursor.fetchall())
   ```

### Login Dialog Not Appearing

The login dialog appears 500ms after app launch. If it doesn't appear:

```python
# Manually trigger login
app.show_login()
```

## API Reference

### Database Class

```python
Database(db_path="data/users.db")
```

Methods:
- `create_user(username, email, password)` - Create new user
- `verify_user(username, password)` - Verify credentials
- `add_portfolio_image(user_id, image_path, prompt)` - Add image
- `get_portfolio_images(user_id)` - Get user's images
- `delete_portfolio_image(image_id, user_id)` - Delete image
- `get_user_portfolio_dir(user_id)` - Get portfolio directory

### AuthManager Class

```python
AuthManager()
```

Methods:
- `login(user_data)` - Log in user
- `logout()` - Log out user
- `get_current_user()` - Get current user data
- `is_logged_in()` - Check login status
- `register_callback(callback)` - Register session change callback

## Testing

### Test User Creation

```python
from src.auth.database import Database

db = Database()

# Create test user
success, msg = db.create_user("testuser", "test@example.com", "password123")
print(f"Create user: {success}, {msg}")

# Verify login
success, user = db.verify_user("testuser", "password123")
print(f"Login: {success}, User: {user}")
```

### Test Portfolio

```python
from src.auth.database import Database

db = Database()

# Add test image
db.add_portfolio_image(
    user_id=1,
    image_path="test.png",
    prompt="Test image"
)

# Get images
images = db.get_portfolio_images(1)
print(f"Found {len(images)} images")
```

## Support

For issues or questions:
1. Check this README
2. Review error messages in console
3. Check database and file permissions
4. Ensure all dependencies are installed

## License

Same as parent project.
