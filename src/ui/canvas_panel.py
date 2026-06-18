"""
Drawing canvas panel
"""
import customtkinter as ctk
from tkinter import Canvas, filedialog
from PIL import Image, ImageDraw, ImageTk
from src.ui.theme import Colors, ThemeSettings


class CanvasPanel(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        
        self.canvas_size = 512
        self.drawing = False
        self.last_x = None
        self.last_y = None
        self.pen_size = 5
        
        self.setup_ui()
        
    def setup_ui(self):
        self.configure(fg_color=Colors.BG_DARK)
        
        # Title
        title = ctk.CTkLabel(
            self, 
            text="✏️ Draw Sketch", 
            font=(ThemeSettings.FONT_FAMILY, 16, "bold"),
            text_color=Colors.TEXT_MAIN
        )
        title.pack(pady=10)
        
        # Canvas container with border
        canvas_container = ctk.CTkFrame(
            self, 
            fg_color=Colors.BG_CARD,
            corner_radius=ThemeSettings.CORNER_RADIUS,
            border_width=ThemeSettings.BORDER_WIDTH,
            border_color=Colors.GLASS_BORDER
        )
        canvas_container.pack(pady=10, padx=10)
        
        # Canvas
        self.canvas = Canvas(
            canvas_container,
            width=self.canvas_size,
            height=self.canvas_size,
            bg="white",
            cursor="crosshair",
            highlightthickness=2,
            highlightbackground=Colors.GLASS_BORDER[1] if isinstance(Colors.GLASS_BORDER, tuple) else Colors.GLASS_BORDER
        )
        self.canvas.pack()
        
        # Create PIL image for export
        self.image = Image.new("RGB", (self.canvas_size, self.canvas_size), "white")
        self.draw = ImageDraw.Draw(self.image)
        
        # Bind mouse events
        self.canvas.bind("<Button-1>", self.start_drawing)
        self.canvas.bind("<B1-Motion>", self.draw_line)
        self.canvas.bind("<ButtonRelease-1>", self.stop_drawing)
        
        # Toolbar
        self.create_toolbar()
        
    def create_toolbar(self):
        toolbar = ctk.CTkFrame(
            self,
            fg_color=Colors.BG_CARD,
            corner_radius=ThemeSettings.CORNER_RADIUS,
            border_width=ThemeSettings.BORDER_WIDTH,
            border_color=Colors.GLASS_BORDER
        )
        toolbar.pack(pady=10, fill="x", padx=10)
        
        # Pen size label
        size_label = ctk.CTkLabel(toolbar, text="Pen Size:", font=("Arial", 12))
        size_label.pack(side="left", padx=5)
        
        # Pen size slider
        self.size_slider = ctk.CTkSlider(
            toolbar,
            from_=2,
            to=20,
            number_of_steps=18,
            command=self.change_pen_size,
            width=150
        )
        self.size_slider.set(5)
        self.size_slider.pack(side="left", padx=5)
        
        # Size value label
        self.size_value_label = ctk.CTkLabel(toolbar, text="5px", font=("Arial", 10))
        self.size_value_label.pack(side="left", padx=5)
        
        # Clear button
        clear_btn = ctk.CTkButton(
            toolbar,
            text="🗑️ Clear",
            command=self.clear_canvas,
            width=80,
            fg_color="#ef4444",
            hover_color="#dc2626"
        )
        clear_btn.pack(side="right", padx=5)
        
        # Upload button
        upload_btn = ctk.CTkButton(
            toolbar,
            text="📁 Upload",
            command=self.upload_image,
            width=80
        )
        upload_btn.pack(side="right", padx=5)
        
    def start_drawing(self, event):
        self.drawing = True
        self.last_x = event.x
        self.last_y = event.y
        
    def draw_line(self, event):
        if self.drawing and self.last_x and self.last_y:
            # Draw on canvas
            self.canvas.create_line(
                self.last_x, self.last_y, event.x, event.y,
                fill="black",
                width=self.pen_size,
                capstyle="round",
                smooth=True
            )
            
            # Draw on PIL image
            self.draw.line(
                [self.last_x, self.last_y, event.x, event.y],
                fill="black",
                width=int(self.pen_size)
            )
            
            self.last_x = event.x
            self.last_y = event.y
            
    def stop_drawing(self, event):
        self.drawing = False
        self.last_x = None
        self.last_y = None
        
    def change_pen_size(self, value):
        self.pen_size = int(value)
        self.size_value_label.configure(text=f"{int(value)}px")
        
    def clear_canvas(self):
        self.canvas.delete("all")
        self.image = Image.new("RGB", (self.canvas_size, self.canvas_size), "white")
        self.draw = ImageDraw.Draw(self.image)
        
    def upload_image(self):
        file_path = filedialog.askopenfilename(
            title="Select an image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
        )
        
        if file_path:
            try:
                # Load and resize image
                img = Image.open(file_path)
                img = img.convert("RGB")
                img = img.resize((self.canvas_size, self.canvas_size), Image.Resampling.LANCZOS)
                
                # Clear canvas and set new image
                self.clear_canvas()
                self.image = img
                self.draw = ImageDraw.Draw(self.image)
                
                # Display on canvas
                photo = ImageTk.PhotoImage(img)
                self.canvas.create_image(0, 0, image=photo, anchor="nw")
                self.canvas.image = photo  # Keep reference
                
            except Exception as e:
                print(f"Error loading image: {e}")
        
    def get_image(self):
        """Return current canvas as PIL Image"""
        return self.image
