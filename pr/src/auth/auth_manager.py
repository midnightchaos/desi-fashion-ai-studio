"""
Authentication Manager - handles user sessions
"""


class AuthManager:
    def __init__(self):
        self.current_user = None
        self.is_authenticated = False
        self.session_callbacks = []
    
    def login(self, user_data):
        """Log in a user"""
        self.current_user = user_data
        self.is_authenticated = True
        self._notify_callbacks('login', user_data)
    
    def logout(self):
        """Log out current user"""
        user_data = self.current_user
        self.current_user = None
        self.is_authenticated = False
        self._notify_callbacks('logout', user_data)
    
    def get_current_user(self):
        """Get current user data"""
        return self.current_user
    
    def is_logged_in(self):
        """Check if user is logged in"""
        return self.is_authenticated
    
    def register_callback(self, callback):
        """Register a callback for session changes"""
        self.session_callbacks.append(callback)
    
    def _notify_callbacks(self, event, user_data):
        """Notify all registered callbacks"""
        for callback in self.session_callbacks:
            try:
                callback(event, user_data)
            except Exception as e:
                print(f"Error in session callback: {e}")
