# Run this Python script to create all necessary files
import os

# File contents dictionary
files = {
    "src/__init__.py": "",
    
    "src/main.py": '''"""
FashionAI Studio - Main Application Entry Point
"""
import customtkinter as ctk
from src.ui.main_window import MainWindow
from src.utils.config import load_config
import sys

def main():
    try:
        # Set appearance mode and color theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Load configuration
        config = load_config()
        
        # Create and run app
        app = MainWindow()
        app.mainloop()
        
    except Exception as e:
        print(f"Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
''',

    "src/ui/__init__.py": "",
    
    "src/ui/main_window.py": '''"""
Main application window
"""
import customtkinter as ctk
from src.ui.canvas_panel import CanvasPanel
from src.ui.results_panel import ResultsPanel
from src.ui.controls_panel import ControlsPanel

class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window configuration
        self.title("FashionAI Studio")
        self.geometry("1200x800")
        self.minsize(1000, 700)
        
        # Create layout
        self.setup_ui()
        
    def setup_ui(self):
        # Configure grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)
        self.grid_columnconfigure(2, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Header
        self.header = ctk.CTkLabel(
            self,
            text="🎨 FashionAI Studio",
            font=("Arial", 24, "bold")
        )
        self.header.grid(row=0, column=0, columnspan=3, pady=20, sticky="ew")
        
        # Left panel - Canvas
        self.canvas_panel = CanvasPanel(self)
        self.canvas_panel.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")
        
        # Center panel - Results
        self.results_panel = ResultsPanel(self)
        self.results_panel.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")
        
        # Right panel - Controls
        self.controls_panel = ControlsPanel(self, self.canvas_panel, self.results_panel)
        self.controls_panel.grid(row=1, column=2, padx=10, pady=10, sticky="nsew")
''',

    "src/ui/canvas_panel.py": '''"""
Drawing canvas panel
"""
import customtkinter as ctk
from tkinter import Canvas, filedialog
from PIL import Image, ImageDraw, ImageTk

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
        # Title
        title = ctk.CTkLabel(self, text="✏️ Draw Sketch", font=("Arial", 16, "bold"))
        title.pack(pady=10)
        
        # Canvas container with border
        canvas_container = ctk.CTkFrame(self, fg_color="white")
        canvas_container.pack(pady=10, padx=10)
        
        # Canvas
        self.canvas = Canvas(
            canvas_container,
            width=self.canvas_size,
            height=self.canvas_size,
            bg="white",
            cursor="crosshair",
            highlightthickness=2,
            highlightbackground="gray"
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
        toolbar = ctk.CTkFrame(self)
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
''',

    "src/ui/results_panel.py": '''"""
Results display panel
"""
import customtkinter as ctk
from PIL import Image, ImageTk

class ResultsPanel(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        
        self.current_image = None
        self.setup_ui()
        
    def setup_ui(self):
        # Title
        title = ctk.CTkLabel(self, text="🎨 Generated Design", font=("Arial", 16, "bold"))
        title.pack(pady=10)
        
        # Results container
        self.results_container = ctk.CTkFrame(self, fg_color="transparent")
        self.results_container.pack(expand=True, fill="both", padx=10, pady=10)
        
        # Empty state
        self.show_empty_state()
        
    def show_empty_state(self):
        # Clear container
        for widget in self.results_container.winfo_children():
            widget.destroy()
            
        empty_label = ctk.CTkLabel(
            self.results_container,
            text="👈 Draw a sketch and click Generate\\n\\nYour AI-generated design\\nwill appear here",
            font=("Arial", 14),
            text_color="gray"
        )
        empty_label.pack(expand=True)
        
    def show_loading(self):
        # Clear container
        for widget in self.results_container.winfo_children():
            widget.destroy()
            
        loading_label = ctk.CTkLabel(
            self.results_container,
            text="⏳ Generating your design...\\n\\nThis may take 10-30 seconds",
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
        
        # Resize image to fit
        display_size = 500
        img_copy = image.copy()
        img_copy.thumbnail((display_size, display_size), Image.Resampling.LANCZOS)
        
        # Convert to PhotoImage
        photo = ImageTk.PhotoImage(img_copy)
        
        # Display image
        img_label = ctk.CTkLabel(self.results_container, image=photo, text="")
        img_label.image = photo  # Keep reference
        img_label.pack(expand=True, pady=20)
        
        # Buttons frame
        btn_frame = ctk.CTkFrame(self.results_container, fg_color="transparent")
        btn_frame.pack(pady=10)
        
        # Save button
        save_btn = ctk.CTkButton(
            btn_frame,
            text="💾 Save",
            command=self.save_image,
            width=100
        )
        save_btn.pack(side="left", padx=5)
        
        # New generation button
        new_btn = ctk.CTkButton(
            btn_frame,
            text="🔄 Generate New",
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
            text=f"❌ Error:\\n\\n{error_message}\\n\\nPlease check your API token\\nand try again",
            font=("Arial", 14),
            text_color="#ef4444"
        )
        error_label.pack(expand=True)
        
    def save_image(self):
        """Save current image to file"""
        if self.current_image:
            from tkinter import filedialog
            file_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")]
            )
            
            if file_path:
                try:
                    self.current_image.save(file_path)
                    print(f"Image saved to {file_path}")
                except Exception as e:
                    print(f"Error saving image: {e}")
''',

    "src/ui/controls_panel.py": '''"""
Controls panel
"""
import customtkinter as ctk
from src.api.huggingface import HuggingFaceAPI
import threading

class ControlsPanel(ctk.CTkFrame):
    def __init__(self, parent, canvas_panel, results_panel):
        super().__init__(parent)
        
        self.canvas_panel = canvas_panel
        self.results_panel = results_panel
        self.api = HuggingFaceAPI()
        
        self.setup_ui()
        
    def setup_ui(self):
        # Title
        title = ctk.CTkLabel(self, text="⚙️ Controls", font=("Arial", 16, "bold"))
        title.pack(pady=10)
        
        # Prompt section
        prompt_label = ctk.CTkLabel(self, text="Text Prompt:", font=("Arial", 12, "bold"))
        prompt_label.pack(pady=(20, 5), padx=10, anchor="w")
        
        self.prompt_textbox = ctk.CTkTextbox(
            self,
            height=100,
            font=("Arial", 12)
        )
        self.prompt_textbox.pack(padx=10, pady=5, fill="x")
        self.prompt_textbox.insert("1.0", "elegant evening dress, flowing fabric, modern design")
        
        # Generate button
        self.generate_btn = ctk.CTkButton(
            self,
            text="✨ Generate Design",
            command=self.generate_design,
            height=40,
            font=("Arial", 14, "bold"),
            fg_color="#3b82f6",
            hover_color="#2563eb"
        )
        self.generate_btn.pack(padx=10, pady=20, fill="x")
        
        # Settings section
        settings_label = ctk.CTkLabel(self, text="Settings:", font=("Arial", 12, "bold"))
        settings_label.pack(pady=(20, 10), padx=10, anchor="w")
        
        # API Status
        self.status_frame = ctk.CTkFrame(self)
        self.status_frame.pack(padx=10, pady=5, fill="x")
        
        self.status_label = ctk.CTkLabel(
            self.status_frame,
            text="API Status: Checking...",
            font=("Arial", 10)
        )
        self.status_label.pack(pady=5)
        
        # Check API status
        self.check_api_status()
        
        # Instructions
        instructions = """
📝 How to use:

1. Draw your fashion sketch
   or upload an image

2. Describe your design
   in the text prompt

3. Click Generate Design

4. Wait 10-30 seconds
   for AI generation

5. Save or modify result
        """
        
        instructions_label = ctk.CTkLabel(
            self,
            text=instructions,
            font=("Arial", 10),
            justify="left",
            text_color="gray"
        )
        instructions_label.pack(pady=20, padx=10)
        
    def check_api_status(self):
        """Check if API is configured"""
        def check():
            if self.api.test_connection():
                self.status_label.configure(
                    text="✅ API: Connected",
                    text_color="#10b981"
                )
            else:
                self.status_label.configure(
                    text="❌ API: Not configured (add token to .env)",
                    text_color="#ef4444"
                )
        
        thread = threading.Thread(target=check, daemon=True)
        thread.start()
        
    def generate_design(self):
        """Generate design from sketch"""
        # Get sketch image
        sketch = self.canvas_panel.get_image()
        
        # Get prompt
        prompt = self.prompt_textbox.get("1.0", "end-1c").strip()
        if not prompt:
            prompt = "elegant fashion design"
        
        # Show loading
        self.results_panel.show_loading()
        self.generate_btn.configure(state="disabled", text="⏳ Generating...")
        
        # Generate in thread
        def generate():
            try:
                result = self.api.generate_from_sketch(sketch, prompt)
                
                if result:
                    # Update UI in main thread
                    self.after(0, lambda: self.results_panel.show_image(result))
                else:
                    self.after(0, lambda: self.results_panel.show_error("Generation failed. Check API token."))
                    
            except Exception as e:
                self.after(0, lambda: self.results_panel.show_error(str(e)))
                
            finally:
                self.after(0, lambda: self.generate_btn.configure(state="normal", text="✨ Generate Design"))
        
        thread = threading.Thread(target=generate, daemon=True)
        thread.start()
''',

    "src/api/__init__.py": "",
    
    "src/api/huggingface.py": '''"""
HuggingFace API Client
"""
import requests
import io
from PIL import Image
import os
from dotenv import load_dotenv

load_dotenv()

class HuggingFaceAPI:
    def __init__(self):
        self.api_token = os.getenv("HF_API_TOKEN", "")
        self.api_url = "https://api-inference.huggingface.co/models"
        self.headers = {"Authorization": f"Bearer {self.api_token}"}
        
    def generate_from_sketch(self, sketch_image, prompt, model="xinsir/controlnet-scribble-sdxl-1.0"):
        """
        Generate design from sketch
        
        Args:
            sketch_image: PIL Image
            prompt: Text prompt string
            model: Model ID
            
        Returns:
            PIL Image or None
        """
        if not self.api_token:
            print("Error: No API token found. Add HF_API_TOKEN to .env file")
            return None
            
        # Convert PIL image to bytes
        img_byte_arr = io.BytesIO()
        sketch_image.save(img_byte_arr, format='PNG')
        img_byte_arr.seek(0)
        
        # API request
        url = f"{self.api_url}/{model}"
        
        files = {"inputs": img_byte_arr}
        data = {"parameters": {"prompt": prompt}}
        
        try:
            print(f"Sending request to {model}...")
            response = requests.post(
                url,
                headers=self.headers,
                files=files,
                data={"inputs": prompt},
                timeout=120
            )
            
            print(f"Response status: {response.status_code}")
            
            if response.status_code == 200:
                return Image.open(io.BytesIO(response.content))
            else:
                print(f"Error: {response.status_code}")
                print(f"Response: {response.text}")
                return None
                
        except Exception as e:
            print(f"Exception: {str(e)}")
            return None
            
    def test_connection(self):
        """Test API connection"""
        if not self.api_token:
            return False
            
        try:
            # Test with a simple model
            response = requests.get(
                f"{self.api_url}/gpt2",
                headers=self.headers,
                timeout=5
            )
            return response.status_code in [200, 401, 403]  # Any response means connection works
        except:
            return False
''',

    "src/utils/__init__.py": "",
    
    "src/utils/config.py": '''"""
Configuration management
"""
import os
from dotenv import load_dotenv

def load_config():
    """Load configuration from environment"""
    load_dotenv()
    
    return {
        "api_token": os.getenv("HF_API_TOKEN", ""),
        "api_url": os.getenv("HF_API_URL", "https://api-inference.huggingface.co/models"),
        "app_version": os.getenv("APP_VERSION", "1.0.0"),
        "debug": os.getenv("DEBUG", "False").lower() == "true"
    }

def save_config(config):
    """Save configuration to .env file"""
    with open(".env", "w") as f:
        for key, value in config.items():
            f.write(f"{key.upper()}={value}\\n")
''',

    "src/models/__init__.py": "",
}

# Create all files
for filepath, content in files.items():
    # Ensure directory exists
    os.makedirs(os.path.dirname(filepath) if os.path.dirname(filepath) else ".", exist_ok=True)
    
    # Write file
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    
    print(f"✅ Created: {filepath}")

print("\n✅ All source files created successfully!")
print("\n📝 Next steps:")
print("1. Copy .env.example to .env")
print("2. Edit .env and add your HuggingFace API token")
print("3. Run: python -m src.main")