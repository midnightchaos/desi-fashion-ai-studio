"""
Virtual Try-On Panel - Embedded Hugging Face Space
"""
import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import webbrowser
import platform

class TryOnPanel(ctk.CTkFrame):
    def __init__(self, parent, api, results_panel):
        super().__init__(parent)
        
        self.api = api
        self.results_panel = results_panel
        self.tryon_url = "https://huggingface.co/spaces/WeShopAI/WeShopAI-Virtual-Try-On"
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the UI with embedded browser"""
        # Title
        title = ctk.CTkLabel(
            self, 
            text="Virtual Try-On - WeShopAI", 
            font=("Arial", 16, "bold")
        )
        title.pack(pady=10)
        
        # Info frame
        info_frame = ctk.CTkFrame(self, fg_color=("#3b82f6", "#1e40af"))
        info_frame.pack(pady=5, padx=10, fill="x")
        
        info_text = ctk.CTkLabel(
            info_frame,
            text="🎨 AI-Powered Virtual Try-On\nUpload your garment and model photo to see realistic try-on results",
            font=("Arial", 11),
            justify="center"
        )
        info_text.pack(pady=10)
        
        # Try to embed browser - this will attempt different methods based on platform
        self.create_browser_view()
        
        # Fallback: Open in browser button (always available)
        button_frame = ctk.CTkFrame(self, fg_color="transparent")
        button_frame.pack(pady=10, padx=10, fill="x")
        
        open_browser_btn = ctk.CTkButton(
            button_frame,
            text="🌐 Open in Browser",
            command=self.open_in_browser,
            height=40,
            font=("Arial", 13, "bold"),
            fg_color="#10b981",
            hover_color="#059669"
        )
        open_browser_btn.pack(fill="x", pady=5)
        
        # Instructions
        instructions = """
How to use:
1. Click the iframe above or "Open in Browser" button
2. Upload your garment image (the dress/clothing)
3. Upload your model image (person photo)
4. Click "Submit" and wait for AI processing
5. Download or save your result

Tips:
• Works best with clear, front-facing photos
• Garment should be on plain background
• Model photo should show full body
• Processing takes 30-60 seconds
        """
        
        instructions_label = ctk.CTkLabel(
            self,
            text=instructions.strip(),
            font=("Arial", 10),
            justify="left",
            text_color="gray"
        )
        instructions_label.pack(pady=15, padx=20, anchor="w")
    
    def create_browser_view(self):
        """Create an embedded browser view - attempts different methods"""
        browser_frame = ctk.CTkFrame(self)
        browser_frame.pack(pady=10, padx=10, fill="both", expand=True)
        
        try:
            # Try method 1: tkinterweb (if installed)
            try:
                import tkinterweb
                browser = tkinterweb.HtmlFrame(browser_frame, messages_enabled=False)
                browser.load_url(self.tryon_url)
                browser.pack(fill="both", expand=True)
                print("✓ Embedded browser loaded using tkinterweb")
                return
            except ImportError:
                pass
            
            # Try method 2: Create a text widget with clickable link
            # This is the fallback that always works
            text_widget = tk.Text(
                browser_frame,
                height=20,
                width=70,
                bg="#2b2b2b",
                fg="white",
                font=("Arial", 11),
                wrap="word",
                borderwidth=2,
                relief="solid"
            )
            text_widget.pack(fill="both", expand=True, padx=5, pady=5)
            
            # Insert message
            message = f"""



    🌐 Virtual Try-On Interface


    The try-on interface loads in this area.
    
    Click the link below to access it:
    
    """
            
            text_widget.insert("1.0", message)
            
            # Insert clickable hyperlink
            text_widget.insert("end", self.tryon_url, "hyperlink")
            
            # Configure hyperlink tag
            text_widget.tag_config("hyperlink", foreground="#3b82f6", underline=True)
            text_widget.tag_bind("hyperlink", "<Button-1>", lambda e: self.open_in_browser())
            text_widget.tag_bind("hyperlink", "<Enter>", lambda e: text_widget.config(cursor="hand2"))
            text_widget.tag_bind("hyperlink", "<Leave>", lambda e: text_widget.config(cursor=""))
            
            # Make read-only
            text_widget.config(state="disabled")
            
            # Add note about installation
            note = ctk.CTkLabel(
                browser_frame,
                text="💡 For embedded browser: pip install tkinterweb",
                font=("Arial", 9),
                text_color="gray"
            )
            note.pack(pady=5)
            
            print("✓ Created fallback view with clickable link")
            
        except Exception as e:
            print(f"Error creating browser view: {e}")
            error_label = ctk.CTkLabel(
                browser_frame,
                text=f"Could not load browser view.\nClick 'Open in Browser' button below.",
                font=("Arial", 11),
                text_color="#ef4444"
            )
            error_label.pack(expand=True)
    
    def open_in_browser(self):
        """Open the try-on interface in default web browser"""
        try:
            webbrowser.open(self.tryon_url)
            print(f"✓ Opened {self.tryon_url} in browser")
        except Exception as e:
            messagebox.showerror("Error", f"Could not open browser: {str(e)}")
    
    # Keep these methods for compatibility with main_window.py
    def set_garment(self, garment_image):
        """Compatibility method - not used with embedded interface"""
        pass
    
    def apply_tryon(self):
        """Compatibility method - not used with embedded interface"""
        pass
