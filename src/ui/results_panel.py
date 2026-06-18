"""
Results display panel - Enhanced with modification support
"""
import customtkinter as ctk
from PIL import Image, ImageTk
from src.ui.theme import Colors, ThemeSettings


class ResultsPanel(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        
        self.current_image = None
        self.current_image_path = None  # Store path of current image
        self.on_image_ready = None  # Callback when new image is ready
        self.setup_ui()
        
    def setup_ui(self):
        self.configure(fg_color=Colors.BG_DARK)
        
        # Title
        title = ctk.CTkLabel(
            self, 
            text="Generated Design", 
            font=(ThemeSettings.FONT_FAMILY, 16, "bold"),
            text_color=Colors.TEXT_MAIN
        )
        title.pack(pady=10)
        
        # Results container
        self.results_container = ctk.CTkFrame(
            self, 
            fg_color=Colors.BG_CARD,
            corner_radius=ThemeSettings.CORNER_RADIUS,
            border_width=ThemeSettings.BORDER_WIDTH,
            border_color=Colors.GLASS_BORDER
        )
        self.results_container.pack(expand=True, fill="both", padx=10, pady=10)
        
        # Empty state
        self.show_empty_state()
        
    def show_empty_state(self):
        # Clear container
        for widget in self.results_container.winfo_children():
            widget.destroy()
            
        empty_label = ctk.CTkLabel(
            self.results_container,
            text="Draw a sketch and click Generate\n\nYour AI-generated design\nwill appear here",
            font=("Arial", 14),
            text_color="gray"
        )
        empty_label.pack(expand=True)
        
    def show_loading(self, message="Generating your design..."):
        # Clear container
        for widget in self.results_container.winfo_children():
            widget.destroy()
            
        loading_label = ctk.CTkLabel(
            self.results_container,
            text=f"{message}\n\nThis may take 10-30 seconds",
            font=("Arial", 14)
        )
        loading_label.pack(expand=True)
        
        # Add progress bar
        progress = ctk.CTkProgressBar(self.results_container, mode="indeterminate")
        progress.pack(pady=20)
        progress.start()
        
    def show_image(self, image):
        """Display generated image"""
        # Clear container
        for widget in self.results_container.winfo_children():
            widget.destroy()
            
        self.current_image = image
        
        # Notify that image is ready (for modification panel)
        if self.on_image_ready:
            self.on_image_ready(image)
        
        # Resize image to fit
        display_size = 500
        img_copy = image.copy()
        img_copy.thumbnail((display_size, display_size), Image.Resampling.LANCZOS)
        
        # Convert to CTkImage for better display
        from customtkinter import CTkImage
        ctk_image = CTkImage(
            light_image=img_copy,
            dark_image=img_copy,
            size=img_copy.size
        )
        
        # Display image
        img_label = ctk.CTkLabel(self.results_container, image=ctk_image, text="")
        img_label.image = ctk_image  # Keep reference
        img_label.pack(expand=True, pady=20)
        
        # Buttons frame
        btn_frame = ctk.CTkFrame(self.results_container, fg_color="transparent")
        btn_frame.pack(pady=10)
        
        # Save button
        save_btn = ctk.CTkButton(
            btn_frame,
            text="Save Image",
            command=self.save_image,
            width=100
        )
        save_btn.pack(side="left", padx=5)
        
        # New generation button
        new_btn = ctk.CTkButton(
            btn_frame,
            text="Generate New",
            command=self.show_empty_state,
            width=120
        )
        new_btn.pack(side="left", padx=5)
        
    def show_error(self, error_message):
        """Display error message"""
        # Clear container
        for widget in self.results_container.winfo_children():
            widget.destroy()
            
        error_label = ctk.CTkLabel(
            self.results_container,
            text=f"Error:\n\n{error_message}\n\nPlease check your API token\nand try again",
            font=("Arial", 14),
            text_color=Colors.DANGER
        )
        error_label.pack(expand=True)
        
    def save_image(self):
        """Save current image to file"""
        if self.current_image:
            from tkinter import filedialog
            import os
            import tempfile
            file_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")]
            )
            
            if file_path:
                try:
                    self.current_image.save(file_path)
                    self.current_image_path = file_path
                    print(f"Image saved to {file_path}")
                except Exception as e:
                    print(f"Error saving image: {e}")
    
    def get_current_image(self):
        """Get the current displayed image"""
        return self.current_image
    
    def get_current_image_path(self):
        """Get the path of current image, saving to temp if needed"""
        if not self.current_image:
            return None
        
        # If we already have a path, return it
        if self.current_image_path and os.path.exists(self.current_image_path):
            return self.current_image_path
        
        # Otherwise, save to temp file
        import tempfile
        import os
        temp_dir = tempfile.gettempdir()
        temp_path = os.path.join(temp_dir, f"fashionai_temp_{id(self.current_image)}.png")
        
        try:
            self.current_image.save(temp_path)
            self.current_image_path = temp_path
            return temp_path
        except Exception as e:
            print(f"Error saving temp image: {e}")
            return None