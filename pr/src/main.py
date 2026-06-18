"""
Main application window - Multi-screen navigation application
"""
import customtkinter as ctk
import subprocess
import sys
import os
import shutil
from datetime import datetime

# Add parent directory to path so we can import src modules
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from src.ui.canvas_panel import CanvasPanel
from src.ui.results_panel import ResultsPanel
from src.ui.controls_panel import ControlsPanel
from src.ui.modification_panel import ModificationPanel
from src.ui.auth_dialog import LoginDialog, RegisterDialog
from src.ui.portfolio_panel import PortfolioPanel
from src.ui.cheap_tryon_panel import CheapTryOnPanel
from src.api.huggingface import HuggingFaceAPI
from src.auth.database import Database
from src.auth.database import Database
from src.auth.auth_manager import AuthManager
from src.ui.theme import Colors, ThemeSettings


class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window configuration
        self.title("Desimorph")
        self.geometry("1600x900")
        self.minsize(1400, 800)
        
        # Set appearance
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        self.configure(fg_color=Colors.BG_DARK)
        
        # Initialize auth system
        self.database = Database()
        self.auth_manager = AuthManager()
        self.auth_manager.register_callback(self.on_auth_change)
        
        # API instance
        self.api = HuggingFaceAPI()
        
        # Current screen
        self.current_screen = None
        
        # Pending import data (for portfolio -> modifications)
        self.pending_import = None
        
        # Create layout
        self.setup_ui()
        
        # Show home screen by default
        self.show_screen("home")
        
        # Show login dialog on startup
        self.after(500, self.show_login_prompt)
        
    def setup_ui(self):
        """Setup the main UI with sidebar navigation"""
        # Configure grid
        self.grid_columnconfigure(0, weight=0)  # Sidebar
        self.grid_columnconfigure(1, weight=1)  # Content area
        self.grid_rowconfigure(0, weight=0)      # Top bar
        self.grid_rowconfigure(1, weight=1)      # Main content
        
        # Top bar
        self.create_top_bar()
        
        # Sidebar navigation
        self.create_sidebar()
        
        # Content area (where screens will be displayed)
        self.content_area = ctk.CTkFrame(self, fg_color="transparent")
        self.content_area.grid(row=1, column=1, sticky="nsew", padx=10, pady=10)
        self.content_area.grid_columnconfigure(0, weight=1)
        self.content_area.grid_rowconfigure(0, weight=1)
        
    def create_top_bar(self):
        """Create the top navigation bar with glassmorphism style"""
        top_bar = ctk.CTkFrame(
            self, 
            height=60, 
            corner_radius=0, 
            fg_color=Colors.BG_SIDEBAR,
            border_width=0
        )
        top_bar.grid(row=0, column=0, columnspan=2, sticky="ew")
        top_bar.grid_propagate(False)
        
        # App title
        title = ctk.CTkLabel(
            top_bar,
            text="🎨 Desimorph",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title.pack(side="left", padx=20)
        
        # Right side - User info and auth
        right_frame = ctk.CTkFrame(top_bar, fg_color="transparent")
        right_frame.pack(side="right", padx=20)
        
        # User label
        self.user_label = ctk.CTkLabel(
            right_frame,
            text="👤 Guest",
            font=ctk.CTkFont(size=14)
        )
        self.user_label.pack(side="left", padx=10)
        
        # Auth buttons frame
        auth_buttons = ctk.CTkFrame(right_frame, fg_color="transparent")
        auth_buttons.pack(side="left", padx=5)
        
        # Login button
        self.login_button = ctk.CTkButton(
            auth_buttons,
            text="Login",
            command=self.show_login,
            width=90,
            height=35,
            font=ctk.CTkFont(size=13)
        )
        self.login_button.pack(side="left", padx=3)
        
        # Register button
        self.register_button = ctk.CTkButton(
            auth_buttons,
            text="Register",
            command=self.show_register,
            width=90,
            height=35,
            font=ctk.CTkFont(size=13),
            fg_color=Colors.SECONDARY,
            hover_color=Colors.PRIMARY
        )
        self.register_button.pack(side="left", padx=3)
        
        # Logout button (initially hidden)
        self.logout_button = ctk.CTkButton(
            auth_buttons,
            text="Logout",
            command=self.logout,
            width=90,
            height=35,
            font=ctk.CTkFont(size=13),
            fg_color="#c44536",
            hover_color="#a33627"
        )
        # Don't pack logout button initially
        
    def create_sidebar(self):
        """Create the sidebar with glassmorphism style"""
        self.sidebar = ctk.CTkFrame(
            self, 
            width=220, 
            corner_radius=0, 
            fg_color=Colors.BG_SIDEBAR,
            border_width=0
        )
        self.sidebar.grid(row=1, column=0, sticky="nsew", padx=0, pady=0)
        self.sidebar.grid_propagate(False)
        
        # Navigation title
        nav_title = ctk.CTkLabel(
            self.sidebar,
            text="NAVIGATION",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=("gray60", "gray40")
        )
        nav_title.pack(pady=(20, 10), padx=20)
        
        # Navigation buttons
        self.nav_buttons = {}
        
        nav_items = [
            ("home", "🏠 Home", "home"),
            ("design", "✨ Design Studio", "design"),
            ("portfolio", "📁 Portfolio", "portfolio"),
            ("tryon", "👗 Virtual Try-On", "tryon"),
            ("modifications", "🔧 Modifications", "modifications"),
        ]
        
        for key, text, screen in nav_items:
            btn = ctk.CTkButton(
                self.sidebar,
                text=text,
                command=lambda s=screen: self.show_screen(s),
                width=180,
                height=45,
                font=ctk.CTkFont(family=ThemeSettings.FONT_FAMILY, size=14),
                anchor="w",
                fg_color="transparent",
                text_color=Colors.TEXT_MAIN,
                hover_color=Colors.BG_CARD,
                corner_radius=ThemeSettings.CORNER_RADIUS
            )
            btn.pack(pady=5, padx=20)
            self.nav_buttons[key] = btn
        
        # Separator
        separator = ctk.CTkFrame(self.sidebar, height=2, fg_color=Colors.GLASS_BORDER)
        separator.pack(fill="x", padx=20, pady=20)
        
        # Settings section
        settings_title = ctk.CTkLabel(
            self.sidebar,
            text="SETTINGS",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=("gray60", "gray40")
        )
        settings_title.pack(pady=(10, 10), padx=20)
        
        # Theme toggle
        self.theme_switch = ctk.CTkSwitch(
            self.sidebar,
            text="🌙 Dark Mode",
            command=self.toggle_theme,
            font=ctk.CTkFont(size=13)
        )
        self.theme_switch.pack(pady=5, padx=20)
        self.theme_switch.select()  # Default to dark mode
        
        # Version info at bottom
        version_label = ctk.CTkLabel(
            self.sidebar,
            text="Version 2.0.0",
            font=ctk.CTkFont(size=10),
            text_color=("gray50", "gray50")
        )
        version_label.pack(side="bottom", pady=20)
        
    def toggle_theme(self):
        """Toggle between light and dark mode"""
        if self.theme_switch.get():
            ctk.set_appearance_mode("dark")
            self.theme_switch.configure(text="🌙 Dark Mode")
        else:
            ctk.set_appearance_mode("light")
            self.theme_switch.configure(text="☀️ Light Mode")
    
    def show_screen(self, screen_name):
        """Show the requested screen"""
        # Destroy current screen if exists
        if self.current_screen:
            self.current_screen.destroy()
        
        # Update button states
        for key, btn in self.nav_buttons.items():
            if key == screen_name or (screen_name in ["home", "design", "tryon", "modifications"] and key == screen_name):
                btn.configure(fg_color=("#3a7ebf", "#1f538d"))
            else:
                btn.configure(fg_color="transparent")
        
        # Create and show new screen
        if screen_name == "home":
            self.current_screen = HomeScreen(self.content_area, self)
        elif screen_name == "design":
            self.current_screen = DesignScreen(self.content_area, self)
        elif screen_name == "portfolio":
            self.current_screen = PortfolioScreen(self.content_area, self)
        elif screen_name == "tryon":
            self.current_screen = TryOnScreen(self.content_area, self)
        elif screen_name == "modifications":
            self.current_screen = ModificationsScreen(self.content_area, self)
        elif screen_name == "cheap_tryon":
            self.current_screen = CheapTryOnPanel(self.content_area, self)
        
        if self.current_screen:
            self.current_screen.pack(fill="both", expand=True)
    
    def show_login_prompt(self):
        """Show login dialog on startup"""
        if not self.auth_manager.is_logged_in():
            login_dialog = LoginDialog(self, self.database, self.auth_manager)
            self.wait_window(login_dialog)
            self.update_user_display()
    
    def show_login(self):
        """Show login dialog"""
        login_dialog = LoginDialog(self, self.database, self.auth_manager)
        self.wait_window(login_dialog)
        self.update_user_display()
    
    def show_register(self):
        """Show registration dialog"""
        register_dialog = RegisterDialog(self, self.database, self.auth_manager)
        self.wait_window(register_dialog)
        self.update_user_display()
    
    def logout(self):
        """Logout current user"""
        from tkinter import messagebox
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.auth_manager.logout()
            messagebox.showinfo("Logged Out", "You have been logged out successfully")
    
    def on_auth_change(self, event, user_data):
        """Handle authentication state changes"""
        self.update_user_display()
        # Refresh portfolio if on portfolio screen
        if isinstance(self.current_screen, PortfolioScreen):
            self.current_screen.refresh_portfolio()
    
    def update_user_display(self):
        """Update user display in navbar"""
        if self.auth_manager.is_logged_in():
            user = self.auth_manager.get_current_user()
            self.user_label.configure(text=f"👤 {user['username']}")
            # Hide login and register buttons
            self.login_button.pack_forget()
            self.register_button.pack_forget()
            # Show logout button
            self.logout_button.pack(side="left", padx=3)
        else:
            self.user_label.configure(text="👤 Guest")
            # Hide logout button
            self.logout_button.pack_forget()
            # Show login and register buttons
            self.login_button.pack(side="left", padx=3)
            self.register_button.pack(side="left", padx=3)


# ==================== SCREEN CLASSES ====================

class HomeScreen(ctk.CTkFrame):
    """Home/Dashboard screen"""
    def __init__(self, parent, main_window):
        super().__init__(parent, fg_color="transparent")
        self.main_window = main_window
        
        # Welcome section
        welcome_frame = ctk.CTkFrame(
            self, 
            fg_color=Colors.BG_CARD, 
            corner_radius=ThemeSettings.CORNER_RADIUS,
            border_width=ThemeSettings.BORDER_WIDTH,
            border_color=Colors.GLASS_BORDER
        )
        welcome_frame.pack(fill="x", pady=20, padx=20)
        
        title = ctk.CTkLabel(
            welcome_frame,
            text="Welcome to Desimorph",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.pack(pady=(30, 10))
        
        subtitle = ctk.CTkLabel(
            welcome_frame,
            text="Create stunning fashion designs with AI-powered tools",
            font=ctk.CTkFont(size=16),
            text_color=("gray30", "gray70")
        )
        subtitle.pack(pady=(0, 30))
        
        # Quick actions
        actions_title = ctk.CTkLabel(
            self,
            text="Quick Actions",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        actions_title.pack(pady=(20, 10), anchor="w", padx=20)
        
        # Action cards
        cards_frame = ctk.CTkFrame(self, fg_color="transparent")
        cards_frame.pack(fill="both", expand=True, padx=20)
        
        cards = [
            ("✨ Start Designing", "Create new fashion designs", "design"),
            ("📁 View Portfolio", "Browse your saved designs", "portfolio"),
            ("👗 Try-On Clothes", "Virtual fitting room", "tryon"),
            ("🔧 Modify Designs", "Edit existing creations", "modifications"),
        ]
        
        for i, (title_text, desc, screen) in enumerate(cards):
            card = ctk.CTkFrame(
                cards_frame, 
                fg_color=Colors.BG_CARD, 
                corner_radius=ThemeSettings.CORNER_RADIUS,
                border_width=ThemeSettings.BORDER_WIDTH,
                border_color=Colors.GLASS_BORDER
            )
            card.grid(row=i//2, column=i%2, padx=10, pady=10, sticky="nsew")
            
            card_title = ctk.CTkLabel(
                card,
                text=title_text,
                font=ctk.CTkFont(size=18, weight="bold")
            )
            card_title.pack(pady=(20, 5))
            
            card_desc = ctk.CTkLabel(
                card,
                text=desc,
                font=ctk.CTkFont(size=13),
                text_color=("gray30", "gray70")
            )
            card_desc.pack(pady=(0, 10))
            
            card_btn = ctk.CTkButton(
                card,
                text="Open",
                command=lambda s=screen: self.main_window.show_screen(s),
                width=120,
                height=35
            )
            card_btn.pack(pady=(10, 20))
        
        cards_frame.grid_columnconfigure(0, weight=1)
        cards_frame.grid_columnconfigure(1, weight=1)


class DesignScreen(ctk.CTkFrame):
    """Design studio screen with canvas, controls, and results"""
    def __init__(self, parent, main_window):
        super().__init__(parent, fg_color="transparent")
        self.main_window = main_window
        
        # Screen title
        title = ctk.CTkLabel(
            self,
            text="Design Studio",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(pady=(0, 20), anchor="w", padx=20)
        
        # Content frame with 3 columns
        content = ctk.CTkFrame(self, fg_color="transparent")
        content.pack(fill="both", expand=True)
        content.grid_columnconfigure(0, weight=1)
        content.grid_columnconfigure(1, weight=2)
        content.grid_columnconfigure(2, weight=1)
        content.grid_rowconfigure(0, weight=1)
        
        # Canvas panel
        self.canvas_panel = CanvasPanel(content)
        self.canvas_panel.grid(row=0, column=0, padx=(0, 5), sticky="nsew")
        
        # Results panel
        self.results_panel = ResultsPanel(content)
        self.results_panel.grid(row=0, column=1, padx=5, sticky="nsew")
        
        # Controls panel
        self.controls_panel = ControlsPanel(
            content,
            self.canvas_panel,
            self.results_panel
        )
        self.controls_panel.grid(row=0, column=2, padx=(5, 0), sticky="nsew")
        
        # Add save button to results
        save_btn = ctk.CTkButton(
            self.results_panel,
            text="💾 Save to Portfolio",
            command=self.save_to_portfolio,
            width=150,
            height=40,
            font=("Arial", 13, "bold"),
            fg_color="green",
            hover_color="darkgreen"
        )
        save_btn.pack(side="bottom", pady=15)
    
    def save_to_portfolio(self):
        """Save current design to portfolio"""
        from tkinter import messagebox
        
        # Check if logged in
        if not self.main_window.auth_manager.is_logged_in():
            messagebox.showwarning("Login Required", "Please login to save designs to your portfolio")
            return
        
        # Get current image
        current_image = self.results_panel.get_current_image()
        
        if not current_image:
            messagebox.showwarning("No Image", "Generate an image first before saving to portfolio!")
            return
        
        try:
            # Get user info
            user = self.main_window.auth_manager.get_current_user()
            user_id = user['id']
            
            # Get prompt
            prompt = self.controls_panel.get_prompt()
            
            # Create portfolio directory if not exists
            portfolio_dir = self.main_window.database.get_user_portfolio_dir(user_id)
            os.makedirs(portfolio_dir, exist_ok=True)
            
            # Generate unique filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"design_{timestamp}.png"
            save_path = os.path.join(portfolio_dir, filename)
            
            # Save image
            current_image.save(save_path)
            print(f"Image saved to: {save_path}")
            
            # Add to database
            success = self.main_window.database.add_portfolio_image(
                user_id,
                save_path,
                prompt
            )
            
            if success:
                messagebox.showinfo("Success", "Design saved to portfolio successfully!")
            else:
                messagebox.showerror("Error", "Failed to save design to database")
                
        except Exception as e:
            print(f"Error saving to portfolio: {e}")
            messagebox.showerror("Error", f"Failed to save design: {str(e)}")


class PortfolioScreen(ctk.CTkFrame):
    """Full-screen portfolio view"""
    def __init__(self, parent, main_window):
        super().__init__(parent, fg_color="transparent")
        self.main_window = main_window
        
        # Header
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 20))
        
        title = ctk.CTkLabel(
            header_frame,
            text="My Portfolio",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(side="left", padx=20)
        
        # Refresh button
        refresh_btn = ctk.CTkButton(
            header_frame,
            text="🔄 Refresh",
            command=self.refresh_portfolio,
            width=100,
            height=35
        )
        refresh_btn.pack(side="right", padx=20)
        
        # Portfolio panel with import callback
        self.portfolio_panel = PortfolioPanel(
            self,
            self.main_window.database,
            self.main_window.auth_manager,
            on_import_callback=self.import_to_modifications
        )
        self.portfolio_panel.pack(fill="both", expand=True, padx=20, pady=(0, 20))
    
    def refresh_portfolio(self):
        """Refresh portfolio contents"""
        self.portfolio_panel.load_portfolio()
    
    def import_to_modifications(self, image, prompt):
        """Import image to modifications screen"""
        # Store the image and prompt for the modifications screen
        self.main_window.pending_import = {'image': image, 'prompt': prompt}
        # Switch to modifications screen
        self.main_window.show_screen("modifications")


class TryOnScreen(ctk.CTkFrame):
    """Virtual Try-On screen - opens in separate native window"""
    def __init__(self, parent, main_window):
        super().__init__(parent, fg_color="transparent")
        self.main_window = main_window
        
        # Title
        title = ctk.CTkLabel(
            self,
            text="Virtual Try-On",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(pady=(0, 20), anchor="w", padx=20)
        
        # Container
        container = ctk.CTkFrame(self, fg_color=("#e0e0e0", "#2b2b2b"))
        container.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Center content
        center_frame = ctk.CTkFrame(container, fg_color="transparent")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")
        
        # Icon
        icon_label = ctk.CTkLabel(
            center_frame,
            text="👗",
            font=ctk.CTkFont(size=72)
        )
        icon_label.pack(pady=(0, 20))
        
        # Description
        desc = ctk.CTkLabel(
            center_frame,
            text="Virtual Try-On Studio\n\nTry on different outfits virtually using AI",
            font=ctk.CTkFont(size=18),
            text_color=("gray30", "gray70"),
            justify="center"
        )
        desc.pack(pady=(0, 30))
        
        # Single button to open window
        open_btn = ctk.CTkButton(
            center_frame,
            text="🚀 Open Virtual Try-On",
            command=self.open_tryon_window,
            width=220,
            height=50,
            font=ctk.CTkFont(size=16, weight="bold")
        )
        open_btn.pack(pady=(0, 10))
        
        # New button for cheap.py
        cheap_btn = ctk.CTkButton(
            center_frame,
            text="⚡ Run Cheap Try-On (Local)",
            command=self.run_cheap_tryon,
            width=220,
            height=50,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#e67e22",
            hover_color="#d35400"
        )
        cheap_btn.pack()
    
    def run_cheap_tryon(self):
        """Launch the standalone Virtual Try-On script"""
        import subprocess
        import sys
        
        try:
            # Path to the standalone script
            script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ui', 'cheap_tryon_panel.py')
            
            # Launch as a separate process
            subprocess.Popen([sys.executable, script_path])
            print(f"✓ Launched standalone Try-On: {script_path}")
        except Exception as e:
            from tkinter import messagebox
            messagebox.showerror("Launch Error", f"Failed to start standalone Try-On:\n{e}")
    
    def open_tryon_window(self):
        """Open virtual try-on in browser"""
        import webbrowser
        from tkinter import messagebox
        
        # Try multiple working VTON spaces
        vton_urls = [
            "https://huggingface.co/spaces/WeShopAI/WeShopAI-Virtual-Try-On",  # WeShopAI - New primary
            "https://levihsu-ootdiffusion.hf.space",  # OOTDiffusion - Alternative
            "https://yisol-idm-vton.hf.space",  # IDM-VTON - Original
        ]
        
        try:
            # Open the first (best) URL
            url = vton_urls[0]
            webbrowser.open(url)
            messagebox.showinfo(
                "Virtual Try-On Opened", 
                f"Virtual Try-On has been opened in your browser.\n\nIf it doesn't work, try these alternatives:\n" +
                "\n".join(f"• {u}" for u in vton_urls[1:])
            )
            print(f"✓ Opened Virtual Try-On: {url}")
        except Exception as e:
            print(f"Error opening browser: {e}")
            messagebox.showerror("Error", f"Failed to open browser: {e}")


class ModificationsScreen(ctk.CTkFrame):
    """Image modification screen"""
    def __init__(self, parent, main_window):
        super().__init__(parent, fg_color="transparent")
        self.main_window = main_window
        
        # Title
        title = ctk.CTkLabel(
            self,
            text="Design Modifications",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(pady=(0, 20), anchor="w", padx=20)
        
        # Content with 2 columns
        content = ctk.CTkFrame(self, fg_color="transparent")
        content.pack(fill="both", expand=True)
        content.grid_columnconfigure(0, weight=2)
        content.grid_columnconfigure(1, weight=1)
        content.grid_rowconfigure(0, weight=1)
        
        # Results panel (shows current/modified images)
        self.results_panel = ResultsPanel(content)
        self.results_panel.grid(row=0, column=0, padx=(0, 10), sticky="nsew")
        
        # Modification controls
        self.modification_panel = ModificationPanel(
            content,
            self.main_window.api,
            self.results_panel,
            lambda: "Current design"  # Dummy prompt getter
        )
        self.modification_panel.grid(row=0, column=1, sticky="nsew")
        
        # Connect results to modification panel
        self.results_panel.on_image_ready = self.modification_panel.set_current_image
        
        # Add load from portfolio button
        load_btn = ctk.CTkButton(
            self.results_panel,
            text="📁 Load from Portfolio",
            command=self.load_from_portfolio,
            width=150,
            height=40
        )
        load_btn.pack(side="bottom", pady=15)
        
        # Check if there's a pending import
        self.after(100, self.check_pending_import)
    
    def check_pending_import(self):
        """Check if there's an image waiting to be imported"""
        if self.main_window.pending_import is not None:
            import_data = self.main_window.pending_import
            # Load the image
            self.results_panel.show_image(import_data['image'])
            self.modification_panel.set_current_image(import_data['image'], import_data['prompt'])
            # Clear the pending import
            self.main_window.pending_import = None
    
    def load_from_portfolio(self):
        """Open portfolio to select image for modification"""
        self.main_window.show_screen("portfolio")


if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()

