"""
Main application window - with try-on support and Gradio embed
"""
import customtkinter as ctk
from src.ui.canvas_panel import CanvasPanel
from src.ui.results_panel import ResultsPanel
from src.ui.controls_panel import ControlsPanel
from src.ui.modification_panel import ModificationPanel
from src.ui.tryon_panel import TryOnPanel
from src.ui.gradio_panel import GradioPanel
from src.api.huggingface import HuggingFaceAPI

class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window configuration
        self.title("Desimorph")
        self.geometry("1600x1200")  # Increased height for Gradio embed
        self.minsize(1400, 1000)
        
        # API instance
        self.api = HuggingFaceAPI()
        
        # Create layout
        self.setup_ui()
        
    def setup_ui(self):
        # Configure grid - 5 columns and 2 rows
        self.grid_columnconfigure(0, weight=1)   # Canvas
        self.grid_columnconfigure(1, weight=2)   # Results
        self.grid_columnconfigure(2, weight=1)   # Controls
        self.grid_columnconfigure(3, weight=1)   # Modifications
        self.grid_columnconfigure(4, weight=1)   # Try-On
        self.grid_rowconfigure(1, weight=2)      # Main content (larger)
        self.grid_rowconfigure(2, weight=1)      # Gradio embed at bottom
        
        # Header
        self.header = ctk.CTkLabel(
            self,
            text="Desimorph - Design, Customize & Try-On",
            font=("Arial", 24, "bold")
        )
        self.header.grid(row=0, column=0, columnspan=5, pady=20, sticky="ew")
        
        # Left panel - Canvas
        self.canvas_panel = CanvasPanel(self)
        self.canvas_panel.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")
        
        # Center panel - Results
        self.results_panel = ResultsPanel(self)
        self.results_panel.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")
        
        # Right panel - Controls
        self.controls_panel = ControlsPanel(self, self.canvas_panel, self.results_panel)
        self.controls_panel.grid(row=1, column=2, padx=10, pady=10, sticky="nsew")
        
        # Modification panel
        self.modification_panel = ModificationPanel(
            self,
            self.api,
            self.results_panel,
            self.controls_panel.get_prompt
        )
        self.modification_panel.grid(row=1, column=3, padx=10, pady=10, sticky="nsew")
        
        # Try-On panel
        self.tryon_panel = TryOnPanel(self, self.api, self.results_panel)
        self.tryon_panel.grid(row=1, column=4, padx=10, pady=10, sticky="nsew")
        
        # Gradio panel at the bottom (spans all columns)
        self.gradio_panel = GradioPanel(self)
        self.gradio_panel.grid(row=2, column=0, columnspan=5, padx=10, pady=10, sticky="nsew")
        
        # Connect results to other panels
        self.results_panel.on_image_ready = self.on_image_generated
    
    def on_image_generated(self, image):
        """Called when a new image is generated"""
        # Update modification panel
        self.modification_panel.set_current_image(image)
        
        # Update try-on panel
        self.tryon_panel.set_garment(image)

