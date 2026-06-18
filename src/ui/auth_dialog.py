"""
Login Dialog
"""
import customtkinter as ctk
from tkinter import messagebox
from src.ui.theme import Colors, ThemeSettings


class LoginDialog(ctk.CTkToplevel):
    def __init__(self, parent, database, auth_manager):
        super().__init__(parent)
        
        self.database = database
        self.auth_manager = auth_manager
        self.result = None
        
        # Window configuration
        self.title("Login")
        self.geometry("400x350")
        self.resizable(False, False)
        
        # Center window
        self.transient(parent)
        self.grab_set()
        
        self.setup_ui()
        
        # Center on screen
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (400 // 2)
        y = (self.winfo_screenheight() // 2) - (350 // 2)
        self.geometry(f"400x350+{x}+{y}")
    
    def setup_ui(self):
        # Main frame
        main_frame = ctk.CTkFrame(self, corner_radius=ThemeSettings.CORNER_RADIUS, fg_color=Colors.BG_CARD)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Title
        title = ctk.CTkLabel(
            main_frame,
            text="Welcome Back!",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=(20, 30))
        
        # Username
        username_label = ctk.CTkLabel(
            main_frame,
            text="Username",
            font=("Arial", 12)
        )
        username_label.pack(pady=(10, 5))
        
        self.username_entry = ctk.CTkEntry(
            main_frame,
            width=300,
            height=40,
            placeholder_text="Enter your username"
        )
        self.username_entry.pack(pady=(0, 15))
        self.username_entry.bind("<Return>", lambda e: self.password_entry.focus())
        
        # Password
        password_label = ctk.CTkLabel(
            main_frame,
            text="Password",
            font=("Arial", 12)
        )
        password_label.pack(pady=(10, 5))
        
        self.password_entry = ctk.CTkEntry(
            main_frame,
            width=300,
            height=40,
            placeholder_text="Enter your password",
            show="●"
        )
        self.password_entry.pack(pady=(0, 20))
        self.password_entry.bind("<Return>", lambda e: self.login())
        
        # Buttons frame
        buttons_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        buttons_frame.pack(pady=20)
        
        # Login button
        login_btn = ctk.CTkButton(
            buttons_frame,
            text="Login",
            command=self.login,
            width=140,
            height=40,
            font=("Arial", 14, "bold")
        )
        login_btn.pack(side="left", padx=5)
        
        # Register button
        register_btn = ctk.CTkButton(
            buttons_frame,
            text="Register",
            command=self.open_register,
            width=140,
            height=40,
            font=("Arial", 14),
            fg_color=Colors.SECONDARY,
            hover_color=Colors.PRIMARY
        )
        register_btn.pack(side="left", padx=5)
        
        # Focus on username
        self.username_entry.focus()
    
    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        if not username or not password:
            messagebox.showwarning("Input Error", "Please enter both username and password")
            return
        
        success, user_data = self.database.verify_user(username, password)
        
        if success:
            self.auth_manager.login(user_data)
            self.result = user_data
            self.destroy()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")
            self.password_entry.delete(0, 'end')
            self.password_entry.focus()
    
    def open_register(self):
        self.withdraw()
        register_dialog = RegisterDialog(self.master, self.database, self.auth_manager)
        self.wait_window(register_dialog)
        
        if register_dialog.result:
            self.result = register_dialog.result
            self.destroy()
        else:
            self.deiconify()


class RegisterDialog(ctk.CTkToplevel):
    def __init__(self, parent, database, auth_manager):
        super().__init__(parent)
        
        self.database = database
        self.auth_manager = auth_manager
        self.result = None
        
        # Window configuration
        self.title("Register")
        self.geometry("400x500")
        self.resizable(False, False)
        
        # Center window
        self.transient(parent)
        self.grab_set()
        
        self.setup_ui()
        
        # Center on screen
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (400 // 2)
        y = (self.winfo_screenheight() // 2) - (500 // 2)
        self.geometry(f"400x500+{x}+{y}")
    
    def setup_ui(self):
        # Main frame
        main_frame = ctk.CTkFrame(self, corner_radius=ThemeSettings.CORNER_RADIUS, fg_color=Colors.BG_CARD)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Title
        title = ctk.CTkLabel(
            main_frame,
            text="Create Account",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=(20, 30))
        
        # Username
        username_label = ctk.CTkLabel(
            main_frame,
            text="Username",
            font=("Arial", 12)
        )
        username_label.pack(pady=(10, 5))
        
        self.username_entry = ctk.CTkEntry(
            main_frame,
            width=300,
            height=40,
            placeholder_text="Choose a username"
        )
        self.username_entry.pack(pady=(0, 15))
        
        # Email
        email_label = ctk.CTkLabel(
            main_frame,
            text="Email",
            font=("Arial", 12)
        )
        email_label.pack(pady=(10, 5))
        
        self.email_entry = ctk.CTkEntry(
            main_frame,
            width=300,
            height=40,
            placeholder_text="Enter your email"
        )
        self.email_entry.pack(pady=(0, 15))
        
        # Password
        password_label = ctk.CTkLabel(
            main_frame,
            text="Password",
            font=("Arial", 12)
        )
        password_label.pack(pady=(10, 5))
        
        self.password_entry = ctk.CTkEntry(
            main_frame,
            width=300,
            height=40,
            placeholder_text="Choose a password",
            show="●"
        )
        self.password_entry.pack(pady=(0, 15))
        
        # Confirm Password
        confirm_label = ctk.CTkLabel(
            main_frame,
            text="Confirm Password",
            font=("Arial", 12)
        )
        confirm_label.pack(pady=(10, 5))
        
        self.confirm_entry = ctk.CTkEntry(
            main_frame,
            width=300,
            height=40,
            placeholder_text="Confirm your password",
            show="●"
        )
        self.confirm_entry.pack(pady=(0, 20))
        self.confirm_entry.bind("<Return>", lambda e: self.register())
        
        # Buttons frame
        buttons_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        buttons_frame.pack(pady=20)
        
        # Register button
        register_btn = ctk.CTkButton(
            buttons_frame,
            text="Register",
            command=self.register,
            width=140,
            height=40,
            font=("Arial", 14, "bold")
        )
        register_btn.pack(side="left", padx=5)
        
        # Cancel button
        cancel_btn = ctk.CTkButton(
            buttons_frame,
            text="Cancel",
            command=self.destroy,
            width=140,
            height=40,
            font=("Arial", 14),
            fg_color=Colors.DANGER,
            hover_color=Colors.SECONDARY
        )
        cancel_btn.pack(side="left", padx=5)
        
        # Focus on username
        self.username_entry.focus()
    
    def register(self):
        username = self.username_entry.get().strip()
        email = self.email_entry.get().strip()
        password = self.password_entry.get()
        confirm = self.confirm_entry.get()
        
        # Validation
        if not username or not email or not password:
            messagebox.showwarning("Input Error", "Please fill in all fields")
            return
        
        if len(username) < 3:
            messagebox.showwarning("Input Error", "Username must be at least 3 characters")
            return
        
        if "@" not in email or "." not in email:
            messagebox.showwarning("Input Error", "Please enter a valid email address")
            return
        
        if len(password) < 6:
            messagebox.showwarning("Input Error", "Password must be at least 6 characters")
            return
        
        if password != confirm:
            messagebox.showwarning("Input Error", "Passwords do not match")
            return
        
        # Create user
        success, message = self.database.create_user(username, email, password)
        
        if success:
            messagebox.showinfo("Success", "Account created successfully!")
            # Auto login
            success, user_data = self.database.verify_user(username, password)
            if success:
                self.auth_manager.login(user_data)
                self.result = user_data
            self.destroy()
        else:
            messagebox.showerror("Registration Failed", message)
