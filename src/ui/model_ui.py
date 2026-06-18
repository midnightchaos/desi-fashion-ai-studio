"""
Model selection panel - Pre-loaded models only
"""
import customtkinter as ctk
from PIL import Image, ImageTk
import os

class ModelPanel(ctk.CTkScrollableFrame):
    def __init__(self, parent, api, results_panel):
        super().__init__(parent, width=250)
        
        self.api = api
        self.results_panel = results_panel
        self.current_model_image = None
        self.current_garment_image = None
        self.selected_model_id = None
        
        # Pre-loaded models info
        self.models = self.get_preloaded_models()
        
        self.setup_ui()
        
    def get_preloaded_models(self):
        """Define pre-loaded models"""
        return [
            {
                "id": "model_1",
                "name": "Model 1",
                "file": "model1.jpg",
                "description": "Female, Front"
            },
            {
                "id": "model_2",
                "name": "Model 2",
                "file": "model2.jpg",
                "description": "Female, Front"
            },
            {
                "id": "model_3",
                "name": "Model 3",
                "file": "model3.jpg",
                "description": "Male, Front"
            },
            {
                "id": "model_4",
                "name": "Model 4",
                "file": "model4.jpg",
                "description": "Male, Front"
            },
            {
                "id": "model_5",
                "name": "Model 5",
                "file": "model5.jpg",
                "description": "Female, Side"
            },
            {
                "id": "model_6",
                "name": "Model 6",
                "file": "model6.jpg",
                "description": "Male, Casual"
            }
        ]
    
    def setup_ui(self):
        # Title
        title = ctk.CTkLabel(self, text="Virtual Try-On", font=("Arial", 16, "bold"))
        title.pack(pady=10)
        
        # Selected model preview
        preview_label = ctk.CTkLabel(self, text="Selected Model:", font=("Arial", 12, "bold"))
        preview_label.pack(pady=(10, 5))
        
        self.preview_container = ctk.CTkFrame(self, fg_color="gray90", width=200, height=300)
        self.preview_container.pack(pady=5, padx=10)
        self.preview_container.pack_propagate(False)
        
        self.preview_label = ctk.CTkLabel(
            self.preview_container,
            text="Select a model\nfrom gallery below",
            font=("Arial", 11),
            text_color="gray"
        )
        self.preview_label.pack(expand=True)
        
        # Model gallery
        gallery_label = ctk.CTkLabel(self, text="Model Gallery:", font=("Arial", 12, "bold"))
        gallery_label.pack(pady=(20, 5))
        
        self.create_model_gallery()
        
        # Try-on button
        self.tryon_btn = ctk.CTkButton(
            self,
            text="Apply to Model",
            command=self.apply_tryon,
            width=200,
            height=40,
            font=("Arial", 14, "bold"),
            fg_color="#10b981",
            hover_color="#059669",
            state="disabled"
        )
        self.tryon_btn.pack(pady=20, padx=10)
        
        # Status
        self.status_label = ctk.CTkLabel(
            self,
            text="Generate a design first",
            font=("Arial", 10),
            text_color="gray"
        )
        self.status_label.pack(pady=5)
        
        # Instructions
        instructions = """
How it works:

1. Generate a design first
2. Select a model below
3. Click "Apply to Model"
4. Wait 20-40 seconds

T