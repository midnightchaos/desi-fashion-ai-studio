"""
Main application window - with modification support
"""
import customtkinter as ctk
import subprocess
import sys
from src.ui.canvas_panel import CanvasPanel
from src.ui.results_panel import ResultsPanel
from src.ui.controls_panel import ControlsPanel
from src.ui.modification_panel import ModificationPanel
from src.api.huggingface import HuggingFaceAPI


class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window configuration
        self.title("Desimorph")
        self.geometry("1400x800")
        self.minsize(1200, 700)
        
        # API instance
        self.api = HuggingFaceAPI()
        
        # Create layout
        self.setup_ui()
        
    def setup_ui(self):
        # Configure grid - now 4 columns
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=1)
        
        # Navigation bar
        navbar = ctk.CTkFrame(self, height=50, corner_radius=0)
        navbar.grid(row=0, column=0, columnspan=4, sticky="ew", padx=0, pady=0)
        
        # VTON button on top left
        vton_button = ctk.CTkButton(
            navbar,
            text="Virtual Try-On",
            command=self.open_vton,
            width=120,
            height=35,
            font=ctk.CTkFont(size=13)
        )
        vton_button.pack(side="left", padx=15, pady=7)
        
        # Header
        self.header = ctk.CTkLabel(
            self,
            text="Desimorph",
            font=("Arial", 24, "bold")
        )
        self.header.grid(row=1, column=0, columnspan=4, pady=20, sticky="ew")
        
        # Left panel - Canvas
        self.canvas_panel = CanvasPanel(self)
        self.canvas_panel.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")
        
        # Center panel - Results
        self.results_panel = ResultsPanel(self)
        self.results_panel.grid(row=2, column=1, padx=10, pady=10, sticky="nsew")
        
        # Right panel - Controls
        self.controls_panel = ControlsPanel(
            self,
            self.canvas_panel,
            self.results_panel
        )
        self.controls_panel.grid(row=2, column=2, padx=10, pady=10, sticky="nsew")
        
        # Far right panel - Modifications
        self.modification_panel = ModificationPanel(
            self,
            self.api,
            self.results_panel,
            self.controls_panel.get_prompt
        )
        self.modification_panel.grid(row=2, column=3, padx=10, pady=10, sticky="nsew")
        
        # Connect results to modification panel
        self.results_panel.on_image_ready = self.modification_panel.set_current_image
    
    def open_vton(self):
        """Open the Virtual Try-On page in separate process"""
        try:
            # Launch as a separate Python process
            subprocess.Popen([sys.executable, "-m", "src.ui.gradio_panel"])
        except Exception as e:
            print(f"Error opening VTON window: {e}")


if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()
