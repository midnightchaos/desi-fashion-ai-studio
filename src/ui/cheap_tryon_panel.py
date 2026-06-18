"""
Cheap Try-On Panel - Manual 2-Image Input
Enhanced with Professional UI and Portfolio Integration
"""
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image
import os
import sys
import threading
import datetime
import shutil

# Add project root to path
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(os.path.dirname(current_dir))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.api.vton_api import VTONAPI
from src.auth.database import Database
from src.ui.theme import Colors, ThemeSettings

class FullscreenViewer(ctk.CTkToplevel):
    def __init__(self, parent, image_path):
        super().__init__(parent)
        self.title("Fullscreen View")
        self.attributes("-fullscreen", True)
        self.configure(fg_color=Colors.BG_DARK)
        self.image_path = image_path
        
        # Close on Escape
        self.bind("<Escape>", lambda e: self.destroy())
        
        # Get screen size
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        
        # Load and scale image
        img = Image.open(image_path)
        img_w, img_h = img.size
        
        # Calculate scaling to fit screen
        ratio = min(screen_width / img_w, screen_height / img_h)
        new_size = (int(img_w * ratio), int(img_h * ratio))
        
        ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=new_size)
        
        # Display image
        self.label = ctk.CTkLabel(self, image=ctk_img, text="")
        self.label.pack(expand=True, fill="both")
        
        # Controls frame
        self.controls = ctk.CTkFrame(self, fg_color="transparent")
        self.controls.place(relx=0.5, rely=0.92, anchor="center")
        
        self.download_btn = ctk.CTkButton(
            self.controls,
            text="💾 Download PNG",
            command=self.download_image,
            fg_color=Colors.PRIMARY,
            hover_color=Colors.SECONDARY,
            width=180,
            height=40,
            font=ctk.CTkFont(family=ThemeSettings.FONT_FAMILY, size=14, weight="bold")
        )
        self.download_btn.pack(side="left", padx=10)
        
        self.close_btn = ctk.CTkButton(
            self.controls,
            text="❌ Close (ESC)",
            command=self.destroy,
            fg_color=Colors.BG_CARD,
            hover_color=Colors.DANGER,
            width=120,
            height=40,
            font=ctk.CTkFont(family=ThemeSettings.FONT_FAMILY, size=14)
        )
        self.close_btn.pack(side="left", padx=10)

    def download_image(self):
        dest = filedialog.asksaveasfilename(
            defaultextension=".png", 
            filetypes=[("PNG files", "*.png")],
            initialfile=f"tryon_result_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        )
        if dest:
            import shutil
            shutil.copy(self.image_path, dest)
            messagebox.showinfo("Export Successful", f"Design exported to:\n{dest}")

class CheapTryOnPanel(ctk.CTkFrame):
    def __init__(self, parent, main_window=None):
        super().__init__(parent, fg_color="transparent")
        self.main_window = main_window
        self.api = VTONAPI()
        self.database = Database()
        
        self.model_path = None
        self.cloth_path = None
        self.result_path = None
        
        self.setup_ui()
        
    def setup_ui(self):
        # Configure grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        
        # Header
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.grid(row=0, column=0, columnspan=2, pady=(10, 20), sticky="ew", padx=20)
        
        title = ctk.CTkLabel(
            header_frame, 
            text="⚡ Virtual Try-On Studio", 
            font=ctk.CTkFont(family=ThemeSettings.FONT_FAMILY, size=28, weight="bold"),
            text_color=Colors.PRIMARY
        )
        title.pack(side="left")
        
        # Input Section
        input_frame = ctk.CTkFrame(
            self, 
            fg_color=Colors.BG_CARD, 
            corner_radius=ThemeSettings.CORNER_RADIUS,
            border_width=ThemeSettings.BORDER_WIDTH,
            border_color=Colors.GLASS_BORDER
        )
        input_frame.grid(row=1, column=0, columnspan=2, padx=20, pady=(0, 20), sticky="ew")
        input_frame.grid_columnconfigure(0, weight=1)
        input_frame.grid_columnconfigure(1, weight=1)
        
        # 1. Model Image Selection
        self.create_image_slot(input_frame, "1. Model Image (Person)", 0, "model")
        
        # 2. Cloth Image Selection
        self.create_image_slot(input_frame, "2. Cloth Image (Garment)", 1, "cloth")
        
        # Lower Section (Controls & Results)
        main_content = ctk.CTkFrame(self, fg_color="transparent")
        main_content.grid(row=2, column=0, columnspan=2, padx=20, sticky="nsew")
        main_content.grid_columnconfigure(0, weight=1)
        main_content.grid_rowconfigure(1, weight=1)
        
        # Controls
        controls_frame = ctk.CTkFrame(main_content, fg_color="transparent")
        controls_frame.grid(row=0, column=0, pady=10, sticky="ew")
        
        self.generate_btn = ctk.CTkButton(
            controls_frame,
            text="✨ Generate Try-On",
            command=self.start_generation,
            width=280,
            height=50,
            font=ctk.CTkFont(family=ThemeSettings.FONT_FAMILY, size=18, weight="bold"),
            fg_color=Colors.PRIMARY,
            hover_color=Colors.SECONDARY,
            corner_radius=ThemeSettings.CORNER_RADIUS
        )
        self.generate_btn.pack(side="left", padx=10)
        
        self.progress_label = ctk.CTkLabel(
            controls_frame,
            text="Ready",
            font=ctk.CTkFont(family=ThemeSettings.FONT_FAMILY, size=14),
            text_color=Colors.TEXT_DIM
        )
        self.progress_label.pack(side="left", padx=20)
        
        # Result Area
        self.result_container = ctk.CTkFrame(
            main_content,
            fg_color=Colors.BG_CARD,
            corner_radius=ThemeSettings.CORNER_RADIUS,
            border_width=ThemeSettings.BORDER_WIDTH,
            border_color=Colors.GLASS_BORDER
        )
        self.result_container.grid(row=1, column=0, sticky="nsew", pady=(0, 20))
        
        self.result_label = ctk.CTkLabel(
            self.result_container,
            text="AI-Generated result will appear here",
            text_color=Colors.TEXT_DIM,
            font=ctk.CTkFont(family=ThemeSettings.FONT_FAMILY, size=16),
            cursor="hand2"
        )
        self.result_label.pack(expand=True, fill="both", padx=20, pady=20)
        self.result_label.bind("<Button-1>", lambda e: self.open_fullscreen())
        
        # Result Actions (Initially hidden)
        self.actions_frame = ctk.CTkFrame(self.result_container, fg_color="transparent")
        
        self.save_portfolio_btn = ctk.CTkButton(
            self.actions_frame,
            text="📁 Save to Portfolio",
            command=self.save_to_portfolio,
            fg_color=Colors.SUCCESS,
            hover_color=Colors.SECONDARY,
            width=180,
            height=40,
            font=ctk.CTkFont(family=ThemeSettings.FONT_FAMILY, size=14, weight="bold")
        )
        self.save_portfolio_btn.pack(side="left", padx=10)
        
        self.download_btn = ctk.CTkButton(
            self.actions_frame,
            text="💾 Download PNG",
            command=self.download_result,
            fg_color=Colors.PRIMARY,
            hover_color=Colors.SECONDARY,
            width=180,
            height=40,
            font=ctk.CTkFont(family=ThemeSettings.FONT_FAMILY, size=14, weight="bold")
        )
        self.download_btn.pack(side="left", padx=10)
        
        self.fullscreen_btn = ctk.CTkButton(
            self.actions_frame,
            text="🔍 Fullscreen",
            command=self.open_fullscreen,
            fg_color=Colors.SECONDARY,
            hover_color=Colors.SECONDARY,
            width=180,
            height=40,
            font=ctk.CTkFont(family=ThemeSettings.FONT_FAMILY, size=14, weight="bold")
        )
        self.fullscreen_btn.pack(side="left", padx=10)

    def create_image_slot(self, parent, label_text, col, attr_key):
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.grid(row=0, column=col, padx=20, pady=20, sticky="nsew")
        
        label = ctk.CTkLabel(
            frame, 
            text=label_text, 
            font=ctk.CTkFont(family=ThemeSettings.FONT_FAMILY, size=16, weight="bold"),
            text_color=Colors.TEXT_MAIN
        )
        label.pack(pady=(0, 10))
        
        display = ctk.CTkLabel(
            frame, 
            text="Click to Upload Image", 
            width=350, 
            height=350, 
            fg_color=Colors.BG_DARK, 
            corner_radius=ThemeSettings.CORNER_RADIUS,
            cursor="hand2"
        )
        display.pack(padx=20, pady=10)
        display.bind("<Button-1>", lambda e, k=attr_key: self.upload_image(k))
        
        setattr(self, f"{attr_key}_display", display)

    def upload_image(self, attr_key):
        path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg *.webp")])
        if path:
            setattr(self, f"{attr_key}_path", path)
            
            # Show preview
            img = Image.open(path)
            # Maintain aspect ratio for preview
            w, h = img.size
            ratio = min(350/w, 350/h)
            img = img.resize((int(w*ratio), int(h*ratio)), Image.LANCZOS)
            
            ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=(int(w*ratio), int(h*ratio)))
            
            display = getattr(self, f"{attr_key}_display")
            display.configure(image=ctk_img, text="")
            
    def open_fullscreen(self):
        """Open the result image in fullscreen"""
        if self.result_path:
            FullscreenViewer(self, self.result_path)

    def start_generation(self):
        if not self.model_path or not self.cloth_path:
            messagebox.showwarning("Incomplete Selection", "Please upload both a model image and a garment image to proceed.")
            return
            
        self.generate_btn.configure(state="disabled", text="⏳ Processing...")
        self.progress_label.configure(text="Initialising AI Engine...", text_color=Colors.PRIMARY)
        if self.actions_frame.winfo_manager():
            self.actions_frame.pack_forget()
        
        # Run in background thread
        threading.Thread(target=self.generate_task, daemon=True).start()

    def generate_task(self):
        try:
            self.result_path = self.api.run_tryon(self.model_path, self.cloth_path)
            self.after(0, self.show_result)
        except Exception as e:
            self.after(0, lambda: self.handle_error(str(e)))

    def show_result(self):
        self.generate_btn.configure(state="normal", text="✨ Generate Try-On")
        self.progress_label.configure(text="✅ Transformation Successful!", text_color="#27ae60")
        
        img = Image.open(self.result_path)
        # Scale to fit result area
        w, h = img.size
        ratio = min(800/w, 500/h)
        new_size = (int(w*ratio), int(h*ratio))
        
        ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=new_size)
        self.result_label.configure(image=ctk_img, text="")
        
        # Show action buttons
        self.actions_frame.pack(side="bottom", pady=20)

    def handle_error(self, error):
        self.generate_btn.configure(state="normal", text="✨ Generate Try-On")
        self.progress_label.configure(text="❌ Process Failed", text_color=Colors.DANGER)
        messagebox.showerror("AI Engine Error", f"The Virtual Try-On process failed:\n\n{error}")

    def download_result(self):
        if not self.result_path: return
        dest = filedialog.asksaveasfilename(
            defaultextension=".png", 
            filetypes=[("PNG files", "*.png")],
            initialfile=f"tryon_result_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        )
        if dest:
            shutil.copy(self.result_path, dest)
            messagebox.showinfo("Export Successful", f"Design exported to:\n{dest}")

    def save_to_portfolio(self):
        """Save result to user's portfolio in database"""
        if not self.result_path: return
        
        # Default user ID for standalone mode
        user_id = 1 
        
        # In a real scenario, we'd need a way to pass the current user session to the standalone script
        # For now, we'll try to use the first user in the database or show a warning
        try:
            # Create user-specific portfolio directory
            portfolio_dir = self.database.get_user_portfolio_dir(user_id)
            os.makedirs(portfolio_dir, exist_ok=True)
            
            # Generate unique path
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"tryon_{timestamp}.png"
            final_path = os.path.join(portfolio_dir, filename)
            
            # Copy result to portfolio
            shutil.copy(self.result_path, final_path)
            
            # Add to database
            success = self.database.add_portfolio_image(
                user_id=user_id,
                image_path=final_path,
                prompt="Virtual Try-On Transformation"
            )
            
            if success:
                messagebox.showinfo("Portfolio Updated", "Successfully saved this design to your portfolio!")
            else:
                messagebox.showerror("Database Error", "Failed to record entry in portfolio database.")
        except Exception as e:
            messagebox.showerror("System Error", f"An error occurred while saving to portfolio:\n{e}")

if __name__ == "__main__":
    root = ctk.CTk()
    root.title("Desimorph Virtual Try-On Studio")
    root.geometry("1100x900")
    ctk.set_appearance_mode("dark")
    
    panel = CheapTryOnPanel(root)
    panel.pack(fill="both", expand=True)
    
    root.mainloop()
