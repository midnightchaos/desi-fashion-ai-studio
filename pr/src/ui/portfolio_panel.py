"""
Portfolio Panel - Pinterest-style image gallery
"""
import customtkinter as ctk
from PIL import Image, ImageTk
import os
from tkinter import messagebox
import shutil
from datetime import datetime
from src.ui.theme import Colors


class PortfolioPanel(ctk.CTkScrollableFrame):
    def __init__(self, parent, database, auth_manager, on_import_callback=None):
        super().__init__(parent, corner_radius=10)
        
        self.database = database
        self.auth_manager = auth_manager
        self.images_data = []
        self.image_widgets = []
        self.on_import_callback = on_import_callback  # Callback for importing to modifications
        
        self.setup_ui()
        self.load_portfolio()
    
    def setup_ui(self):
        # Header
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="x", padx=10, pady=(10, 5))
        
        title = ctk.CTkLabel(
            header_frame,
            text="🎨 Portfolio",
            font=("Arial", 18, "bold")
        )
        title.pack(side="left")
        
        # Refresh button
        refresh_btn = ctk.CTkButton(
            header_frame,
            text="↻",
            width=40,
            height=30,
            command=self.load_portfolio,
            font=("Arial", 16)
        )
        refresh_btn.pack(side="right")
        
        # Images container
        self.images_container = ctk.CTkFrame(self, fg_color="transparent")
        self.images_container.pack(fill="both", expand=True, padx=5, pady=5)
    
    def load_portfolio(self):
        """Load portfolio images from database"""
        # Clear existing widgets
        for widget in self.image_widgets:
            widget.destroy()
        self.image_widgets.clear()
        
        if not self.auth_manager.is_logged_in():
            no_user_label = ctk.CTkLabel(
                self.images_container,
                text="Please log in to view your portfolio",
                font=("Arial", 12),
                text_color=Colors.TEXT_DIM
            )
            no_user_label.pack(pady=50)
            self.image_widgets.append(no_user_label)
            return
        
        user = self.auth_manager.get_current_user()
        self.images_data = self.database.get_portfolio_images(user['id'])
        
        if not self.images_data:
            empty_label = ctk.CTkLabel(
                self.images_container,
                text="No images yet\n\nSave generated images to your portfolio!",
                font=("Arial", 12),
                text_color=Colors.TEXT_DIM
            )
            empty_label.pack(pady=50)
            self.image_widgets.append(empty_label)
            return
        
        # Display images in grid
        self.display_images()
    
    def display_images(self):
        """Display images in Pinterest-style grid"""
        columns = 2
        
        for idx, img_data in enumerate(self.images_data):
            row = idx // columns
            col = idx % columns
            
            # Create image card
            card = self.create_image_card(img_data)
            card.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
            self.image_widgets.append(card)
        
        # Configure grid weights
        for i in range(columns):
            self.images_container.grid_columnconfigure(i, weight=1)
    
    def create_image_card(self, img_data):
        """Create a card for an image"""
        card = ctk.CTkFrame(self.images_container, corner_radius=10)
        
        # Load and display image
        try:
            if os.path.exists(img_data['path']):
                img = Image.open(img_data['path'])
                # Resize to fit card
                img.thumbnail((200, 200), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                
                img_label = ctk.CTkLabel(card, image=photo, text="")
                img_label.image = photo  # Keep reference
                img_label.pack(padx=5, pady=5)
                
                # Make image clickable to view full size
                img_label.bind("<Button-1>", lambda e, p=img_data['path']: self.view_full_image(p))
                img_label.configure(cursor="hand2")
            else:
                error_label = ctk.CTkLabel(
                    card,
                    text="Image not found",
                    text_color="red"
                )
                error_label.pack(padx=5, pady=50)
        except Exception as e:
            error_label = ctk.CTkLabel(
                card,
                text=f"Error loading image",
                text_color=Colors.DANGER
            )
            error_label.pack(padx=5, pady=50)
        
        # Prompt text (truncated)
        if img_data['prompt']:
            prompt_text = img_data['prompt'][:50] + "..." if len(img_data['prompt']) > 50 else img_data['prompt']
            prompt_label = ctk.CTkLabel(
                card,
                text=prompt_text,
                font=("Arial", 10),
                wraplength=180
            )
            prompt_label.pack(padx=5, pady=(0, 5))
        
        # Date
        date_label = ctk.CTkLabel(
            card,
            text=img_data['created_at'].split()[0] if img_data['created_at'] else "Unknown",
            font=("Arial", 9),
            text_color=Colors.TEXT_DIM
        )
        date_label.pack(padx=5, pady=(0, 5))
        
        # Star Rating
        rating_frame = ctk.CTkFrame(card, fg_color="transparent")
        rating_frame.pack(padx=5, pady=(0, 5))
        
        self.create_stars(rating_frame, img_data['id'], img_data.get('rating', 0))
        
        # Action buttons
        btn_frame = ctk.CTkFrame(card, fg_color="transparent")
        btn_frame.pack(fill="x", padx=5, pady=5)
        
        # Import button (if callback is set)
        if self.on_import_callback:
            import_btn = ctk.CTkButton(
                btn_frame,
                text="Import",
                command=lambda: self.import_image(img_data),
                width=80,
                height=25,
                fg_color=Colors.PRIMARY,
                hover_color=Colors.SECONDARY,
                font=("Arial", 10)
            )
            import_btn.pack(side="left", padx=2)
        
        delete_btn = ctk.CTkButton(
            btn_frame,
            text="Delete",
            command=lambda: self.delete_image(img_data['id']),
            width=80,
            height=25,
            fg_color=Colors.DANGER,
            hover_color=Colors.SECONDARY,
            font=("Arial", 10)
        )
        delete_btn.pack(side="right", padx=2)
        
        return card
    
    def create_stars(self, frame, image_id, current_rating):
        """Create 5 clickable stars for rating"""
        stars = []
        for i in range(1, 6):
            star_char = "★" if i <= current_rating else "☆"
            star_label = ctk.CTkLabel(
                frame,
                text=star_char,
                font=("Arial", 18),
                text_color="#FFD700" if i <= current_rating else "gray",
                cursor="hand2"
            )
            star_label.pack(side="left", padx=1)
            star_label.bind("<Button-1>", lambda e, r=i, id=image_id, f=frame: self.set_image_rating(id, r, f))
            stars.append(star_label)
            
    def set_image_rating(self, image_id, rating, frame):
        """Update image rating in database and UI"""
        success = self.database.update_portfolio_image_rating(image_id, rating)
        if success:
            # Update stars in UI
            for widget in frame.winfo_children():
                widget.destroy()
            self.create_stars(frame, image_id, rating)
        else:
            messagebox.showerror("Error", "Failed to update rating")
            
    def view_full_image(self, image_path):
        """Open image in a new window"""
        try:
            if not os.path.exists(image_path):
                messagebox.showerror("Error", "Image file not found")
                return
            
            # Create new window
            viewer = ctk.CTkToplevel(self)
            viewer.title("Image Viewer")
            viewer.geometry("800x800")
            viewer.transient(self)  # Make it a child of parent
            viewer.grab_set()  # Make it modal-like
            
            # Load image
            img = Image.open(image_path)
            # Keep original for reference
            original_img = img.copy()
            # Resize if too large
            img.thumbnail((750, 750), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            
            # Container frame
            container = ctk.CTkFrame(viewer)
            container.pack(expand=True, fill="both", padx=10, pady=10)
            
            # Display image
            img_label = ctk.CTkLabel(container, image=photo, text="")
            img_label.image = photo  # Keep reference
            img_label.original_image = original_img  # Keep original too
            img_label.pack(expand=True, fill="both")
            
            # Close button
            close_btn = ctk.CTkButton(
                viewer,
                text="Close",
                command=viewer.destroy,
                width=100,
                height=35
            )
            close_btn.pack(pady=10)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open image: {str(e)}")
    
    def import_image(self, img_data):
        """Import image to modification panel"""
        if self.on_import_callback:
            try:
                if os.path.exists(img_data['path']):
                    img = Image.open(img_data['path'])
                    prompt = img_data.get('prompt', '')
                    self.on_import_callback(img, prompt)
                    messagebox.showinfo("Success", "Image imported to modifications!")
                else:
                    messagebox.showerror("Error", "Image file not found")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to import image: {str(e)}")
    
    def delete_image(self, image_id):
        """Delete an image from portfolio"""
        result = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this image?"
        )
        
        if result:
            user = self.auth_manager.get_current_user()
            success = self.database.delete_portfolio_image(image_id, user['id'])
            
            if success:
                messagebox.showinfo("Success", "Image deleted from portfolio")
                self.load_portfolio()
            else:
                messagebox.showerror("Error", "Failed to delete image")
    
    def add_image_to_portfolio(self, image_path, prompt=""):
        """Add current generated image to portfolio"""
        if not self.auth_manager.is_logged_in():
            messagebox.showwarning("Not Logged In", "Please log in to save images to portfolio")
            return False
        
        if not os.path.exists(image_path):
            messagebox.showerror("Error", "Image file not found")
            return False
        
        user = self.auth_manager.get_current_user()
        portfolio_dir = self.database.get_user_portfolio_dir(user['id'])
        
        # Ensure directory exists
        os.makedirs(portfolio_dir, exist_ok=True)
        
        # Copy image to portfolio with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"image_{timestamp}.png"
        dest_path = os.path.join(portfolio_dir, filename)
        
        try:
            shutil.copy2(image_path, dest_path)
            
            # Add to database
            success = self.database.add_portfolio_image(user['id'], dest_path, prompt)
            
            if success:
                messagebox.showinfo("Success", "Image added to portfolio!")
                self.load_portfolio()
                return True
            else:
                messagebox.showerror("Error", "Failed to add image to database")
                return False
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save image: {str(e)}")
            return False
