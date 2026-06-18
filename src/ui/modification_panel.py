"""
Modification tools panel - Enhanced with image loading and img2img
"""
import customtkinter as ctk
from tkinter import colorchooser, filedialog, messagebox
from PIL import Image
import os
from src.ui.theme import Colors, ThemeSettings


class ModificationPanel(ctk.CTkScrollableFrame):
    def __init__(self, parent, api, results_panel, original_prompt_callback):
        super().__init__(parent)
        
        self.api = api
        self.results_panel = results_panel
        self.get_original_prompt = original_prompt_callback
        self.current_image = None
        self.current_prompt = ""
        
        self.setup_ui()
        
    def setup_ui(self):
        self.configure(fg_color=Colors.BG_DARK)
        
        # Title
        title = ctk.CTkLabel(
            self, 
            text="Modify Design", 
            font=(ThemeSettings.FONT_FAMILY, 16, "bold"),
            text_color=Colors.TEXT_MAIN
        )
        title.pack(pady=10)
        
        # Method Selection (MOVED TO TOP FOR VISIBILITY)
        self.create_method_selector()
        
        # Load Image Section
        self.create_load_section()
        
        # Color Section
        self.create_color_section()
        
        # Texture Section
        self.create_texture_section()
        
        # Pattern Section
        self.create_pattern_section()
        
        # Advanced Options (without method selector)
        self.create_advanced_options()
        
    def create_method_selector(self):
        """Method selection at the top for visibility"""
        section = ctk.CTkFrame(
            self, 
            fg_color=Colors.SECONDARY,
            corner_radius=ThemeSettings.CORNER_RADIUS,
            border_width=ThemeSettings.BORDER_WIDTH,
            border_color=Colors.GLASS_BORDER
        )
        section.pack(pady=5, padx=10, fill="x")
        
        label = ctk.CTkLabel(
            section, 
            text="🎨 Modification Method:", 
            font=(ThemeSettings.FONT_FAMILY, 12, "bold"),
            text_color=Colors.TEXT_MAIN
        )
        label.pack(pady=5)
        
        # Method selection
        self.method_var = ctk.StringVar(value="direct")
        method_menu = ctk.CTkOptionMenu(
            section,
            variable=self.method_var,
            values=["direct", "ai", "auto"],
            width=180,
            height=35,
            font=("Arial", 12, "bold"),
            dropdown_font=("Arial", 11)
        )
        method_menu.pack(pady=5)
        
        # Method info
        info_frame = ctk.CTkFrame(section, fg_color="transparent")
        info_frame.pack(pady=5, padx=10)
        
        direct_info = ctk.CTkLabel(
            info_frame,
            text="⚡ direct = Fast & Accurate (instant)",
            font=("Arial", 9),
            anchor="w"
        )
        direct_info.pack(fill="x")
        
        ai_info = ctk.CTkLabel(
            info_frame,
            text="🤖 ai = Creative AI-based (30s)",
            font=("Arial", 9),
            anchor="w"
        )
        ai_info.pack(fill="x")
        
        auto_info = ctk.CTkLabel(
            info_frame,
            text="🎯 auto = Best available method",
            font=("Arial", 9),
            anchor="w"
        )
        auto_info.pack(fill="x")
    
    def create_load_section(self):
        """Section to load images"""
        section = ctk.CTkFrame(
            self, 
            fg_color=Colors.BG_CARD,
            corner_radius=ThemeSettings.CORNER_RADIUS,
            border_width=ThemeSettings.BORDER_WIDTH,
            border_color=Colors.GLASS_BORDER
        )
        section.pack(pady=10, padx=10, fill="x")
        
        label = ctk.CTkLabel(
            section, 
            text="📂 Load Image:", 
            font=(ThemeSettings.FONT_FAMILY, 12, "bold"),
            text_color=Colors.TEXT_MAIN
        )
        label.pack(pady=5)
        
        # Load from file button
        load_file_btn = ctk.CTkButton(
            section,
            text="Load from File",
            command=self.load_from_file,
            width=180,
            height=35
        )
        load_file_btn.pack(pady=5)
        
        # Status label
        self.load_status = ctk.CTkLabel(
            section,
            text="No image loaded",
            font=("Arial", 9),
            text_color=Colors.TEXT_DIM
        )
        self.load_status.pack(pady=5)
    
    def create_color_section(self):
        """Color modification tools"""
        section = ctk.CTkFrame(self)
        section.pack(pady=10, padx=10, fill="x")
        
        label = ctk.CTkLabel(section, text="🎨 Change Color:", font=("Arial", 12, "bold"))
        label.pack(pady=5)
        
        # Predefined colors
        colors = [
            ("Red", "#FF0000"),
            ("Blue", "#0000FF"),
            ("Green", "#00FF00"),
            ("Black", "#000000"),
            ("White", "#FFFFFF"),
            ("Gold", "#FFD700"),
            ("Silver", "#C0C0C0"),
            ("Pink", "#FFC0CB")
        ]
        
        # Color grid
        color_grid = ctk.CTkFrame(section, fg_color="transparent")
        color_grid.pack(pady=5)
        
        for i, (name, hex_color) in enumerate(colors):
            row = i // 2
            col = i % 2
            
            btn = ctk.CTkButton(
                color_grid,
                text=name,
                width=100,
                height=30,
                fg_color=hex_color,
                hover_color=self.darken_color(hex_color),
                text_color="white" if name != "White" else "black",
                command=lambda n=name: self.change_color(n)
            )
            btn.grid(row=row, column=col, padx=5, pady=5)
    
    def create_texture_section(self):
        """Texture modification tools"""
        section = ctk.CTkFrame(self)
        section.pack(pady=10, padx=10, fill="x")
        
        label = ctk.CTkLabel(section, text="🧵 Add Texture:", font=("Arial", 12, "bold"))
        label.pack(pady=5)
        
        textures = ["Silk", "Velvet", "Denim", "Leather", "Cotton", "Lace", "Satin", "Wool"]
        
        # Texture dropdown
        self.texture_var = ctk.StringVar(value="Select texture")
        texture_menu = ctk.CTkOptionMenu(
            section,
            variable=self.texture_var,
            values=textures,
            width=200
        )
        texture_menu.pack(pady=5)
        
        apply_texture_btn = ctk.CTkButton(
            section,
            text="Apply Texture",
            command=self.apply_texture,
            width=200,
            height=30
        )
        apply_texture_btn.pack(pady=5)
    
    def create_pattern_section(self):
        """Pattern modification tools"""
        section = ctk.CTkFrame(self)
        section.pack(pady=10, padx=10, fill="x")
        
        label = ctk.CTkLabel(section, text="📐 Add Pattern:", font=("Arial", 12, "bold"))
        label.pack(pady=5)
        
        patterns = ["Stripes", "Polka dots", "Floral", "Geometric", "Animal print", "Plaid", "Checkered"]
        
        # Pattern dropdown
        self.pattern_var = ctk.StringVar(value="Select pattern")
        pattern_menu = ctk.CTkOptionMenu(
            section,
            variable=self.pattern_var,
            values=patterns,
            width=200
        )
        pattern_menu.pack(pady=5)
        
        apply_pattern_btn = ctk.CTkButton(
            section,
            text="Apply Pattern",
            command=self.apply_pattern,
            width=200,
            height=30
        )
        apply_pattern_btn.pack(pady=5)
    
    def create_advanced_options(self):
        """Advanced modification options (strength slider only)"""
        section = ctk.CTkFrame(self, fg_color=Colors.BG_CARD)
        section.pack(pady=10, padx=10, fill="x")
        
        label = ctk.CTkLabel(section, text="⚙️ Advanced:", font=("Arial", 11, "bold"))
        label.pack(pady=5)
        
        # Strength slider (how much to modify)
        strength_label = ctk.CTkLabel(section, text="Modification Strength (for AI/custom):", font=("Arial", 10))
        strength_label.pack(pady=2)
        
        self.strength_slider = ctk.CTkSlider(
            section,
            from_=0.3,
            to=0.9,
            number_of_steps=6
        )
        self.strength_slider.pack(pady=5)
        self.strength_slider.set(0.7)  # Default
        
        strength_value = ctk.CTkLabel(
            section,
            text="0.7 (Balanced)",
            font=("Arial", 9),
            text_color="gray"
        )
        strength_value.pack(pady=2)
        
        # Update label when slider changes
        self.strength_slider.configure(
            command=lambda v: strength_value.configure(text=f"{v:.1f} {'(Subtle)' if v < 0.5 else '(Balanced)' if v < 0.8 else '(Strong)'}")
        )
    
    def load_from_file(self):
        """Load image from file"""
        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                img = Image.open(file_path)
                self.set_current_image(img, "Loaded from file")
                self.load_status.configure(
                    text=f"✓ Loaded: {os.path.basename(file_path)[:20]}...",
                    text_color=Colors.SUCCESS
                )
                
                # Display in results panel
                self.results_panel.show_image(img)
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load image: {str(e)}")
                self.load_status.configure(
                    text="✗ Failed to load",
                    text_color="red"
                )
    
    def set_current_image(self, image, prompt=""):
        """Set the image to be modified"""
        self.current_image = image
        self.current_prompt = prompt
        print(f"Image set for modification. Prompt: {prompt[:50]}...")
    
    def change_color(self, color_name):
        """Change garment color using selected method"""
        if not self.current_image:
            messagebox.showwarning("No Image", "Please load or generate an image first!")
            return
        
        # Get selected method
        method = self.method_var.get()
        
        print(f"\n{'='*60}")
        print(f"User requested color change to: {color_name}")
        print(f"Method: {method}")
        print(f"{'='*60}\n")
        
        self.results_panel.show_loading(f"Changing color to {color_name} ({method})...")
        
        def modify():
            try:
                original_prompt = self.current_prompt or self.get_original_prompt()
                print(f"Original prompt: {original_prompt}")
                
                # Use the selected method
                result = self.api.change_color(
                    self.current_image,
                    color_name,
                    original_prompt=original_prompt,
                    method=method
                )
                
                if result:
                    print("✓ Color change successful!")
                    self.after(0, lambda: self.results_panel.show_image(result))
                    self.after(0, lambda: self.set_current_image(result, f"{original_prompt}, {color_name} color"))
                    self.after(0, lambda: self.show_success_notification())
                else:
                    print("✗ Color change returned None")
                    self.after(0, lambda: self.results_panel.show_error("Color change failed"))
                    self.after(0, lambda: messagebox.showerror("Error", "Color change failed. Check console."))
            except Exception as e:
                print(f"✗ Color change error: {e}")
                import traceback
                traceback.print_exc()
                self.after(0, lambda: self.results_panel.show_error(str(e)))
                self.after(0, lambda: messagebox.showerror("Error", f"Failed: {str(e)}"))
        
        import threading
        thread = threading.Thread(target=modify, daemon=True)
        thread.start()
    
    def apply_texture(self):
        """Apply selected texture"""
        texture = self.texture_var.get()
        
        if texture == "Select texture":
            messagebox.showwarning("No Selection", "Please select a texture!")
            return
        
        if not self.current_image:
            messagebox.showwarning("No Image", "Please load or generate an image first!")
            return
        
        modification = f"change fabric texture to {texture.lower()}, detailed {texture.lower()} texture"
        self._apply_modification(modification)
    
    def apply_pattern(self):
        """Apply selected pattern"""
        pattern = self.pattern_var.get()
        
        if pattern == "Select pattern":
            messagebox.showwarning("No Selection", "Please select a pattern!")
            return
        
        if not self.current_image:
            messagebox.showwarning("No Image", "Please load or generate an image first!")
            return
        
        modification = f"add {pattern.lower()} pattern, detailed {pattern.lower()} design"
        self._apply_modification(modification)
    
    def _apply_modification(self, modification_text):
        """Helper method to apply a modification"""
        original_prompt = self.current_prompt or self.get_original_prompt()
        full_prompt = f"{original_prompt}, {modification_text}, high quality, detailed, professional fashion photography"
        
        print(f"\n{'='*60}")
        print(f"Applying modification: {modification_text}")
        print(f"Original prompt: {original_prompt}")
        print(f"Full prompt: {full_prompt}")
        print(f"{'='*60}\n")
        
        self.results_panel.show_loading("Applying modification...")
        
        def modify():
            try:
                strength = self.strength_slider.get()
                print(f"Using strength: {strength}")
                
                result = self.api.modify_image_with_strength(
                    self.current_image,
                    full_prompt,
                    strength=strength
                )
                
                if result:
                    print("✓ Modification successful!")
                    self.after(0, lambda: self.results_panel.show_image(result))
                    self.after(0, lambda: self.set_current_image(result, full_prompt))
                else:
                    print("✗ Modification returned None")
                    self.after(0, lambda: self.results_panel.show_error("Modification failed - no result"))
                    self.after(0, lambda: messagebox.showerror("Error", "Modification failed. Check console."))
            except Exception as e:
                print(f"✗ Modification error: {e}")
                import traceback
                traceback.print_exc()
                self.after(0, lambda: self.results_panel.show_error(str(e)))
                self.after(0, lambda: messagebox.showerror("Error", f"Failed: {str(e)}"))
        
        import threading
        thread = threading.Thread(target=modify, daemon=True)
        thread.start()
    
    def darken_color(self, hex_color):
        """Darken a hex color for hover effect"""
        hex_color = hex_color.lstrip('#')
        r, g, b = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        r, g, b = max(0, r-30), max(0, g-30), max(0, b-30)
        return f'#{r:02x}{g:02x}{b:02x}'
    
    def show_success_notification(self):
        """Show a brief success notification"""
        # Update load status to show success
        self.load_status.configure(
            text="✓ Modification applied successfully!",
            text_color="green"
        )
        
        # Reset after 3 seconds
        self.after(3000, lambda: self.load_status.configure(
            text=f"Image loaded: {self.current_prompt[:30]}..." if self.current_image else "No image loaded",
            text_color="gray"
        ))
