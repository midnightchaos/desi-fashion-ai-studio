"""
Controls panel - Enhanced with steps selector and realistic dress generation
"""
import customtkinter as ctk
from src.api.huggingface import HuggingFaceAPI
import threading
import prompt  # Import the new expansion script
import webbrowser
import os
from src.ui.theme import Colors, ThemeSettings


class ControlsPanel(ctk.CTkFrame):
    def __init__(self, parent, canvas_panel, results_panel):
        super().__init__(parent)
        
        self.canvas_panel = canvas_panel
        self.results_panel = results_panel
        self.api = HuggingFaceAPI()
        
        self.setup_ui()
        
    def setup_ui(self):
        # Create a scrollable frame for all controls
        scrollable_frame = ctk.CTkScrollableFrame(
            self,
            fg_color=Colors.BG_DARK,
            border_width=ThemeSettings.BORDER_WIDTH,
            border_color=Colors.GLASS_BORDER,
            corner_radius=ThemeSettings.CORNER_RADIUS
        )
        scrollable_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Title
        title = ctk.CTkLabel(scrollable_frame, text="Controls", font=("Arial", 16, "bold"))
        title.pack(pady=10)
        
        # Generation Mode Toggle
        if self.api.has_local_gpu():
            mode_frame = ctk.CTkFrame(
                scrollable_frame, 
                fg_color=Colors.BG_CARD,
                border_width=ThemeSettings.BORDER_WIDTH,
                border_color=Colors.GLASS_BORDER,
                corner_radius=ThemeSettings.CORNER_RADIUS
            )
            mode_frame.pack(padx=10, pady=(10, 5), fill="x")
            
            mode_label = ctk.CTkLabel(
                mode_frame,
                text="🚀 Generation Mode:",
                font=("Arial", 11, "bold")
            )
            mode_label.pack(pady=5)
            
            self.mode_switch = ctk.CTkSwitch(
                mode_frame,
                text="Use Local GPU (UNLIMITED!)",
                command=self.toggle_mode,
                font=("Arial", 11)
            )
            self.mode_switch.pack(pady=5)
            self.mode_switch.select()  # Default to local
            
            mode_info = ctk.CTkLabel(
                mode_frame,
                text="✓ Free, unlimited generations on your GPU\n⚡ First generation downloads model (~6GB)",
                font=("Arial", 9),
                text_color="gray"
            )
            mode_info.pack(pady=5)
        
        # Model Selection
        model_frame = ctk.CTkFrame(scrollable_frame, fg_color="transparent")
        model_frame.pack(padx=10, pady=(10, 5), fill="x")
        
        model_label = ctk.CTkLabel(
            model_frame, 
            text="Model:", 
            font=("Arial", 11, "bold")
        )
        model_label.pack(side="left", padx=(0, 5))
        
        # Model names for display
        self.local_model_names = {
            "stabilityai/stable-diffusion-xl-base-1.0": "SDXL (Best Quality)",
            "runwayml/stable-diffusion-v1-5": "SD 1.5 (Fast)",
            "stabilityai/sdxl-turbo": "SDXL Turbo (Super Fast)",
        }
        
        self.api_model_names = {
            "black-forest-labs/FLUX.1-schnell": "FLUX.1 (Best for Text)",
            "stabilityai/stable-diffusion-xl-base-1.0": "SDXL (API - Limited)",
            "runwayml/stable-diffusion-v1-5": "SD 1.5 (API - Limited)",
            "prompthero/openjourney": "OpenJourney (API)",
        }
        
        # Determine which models to show
        if self.api.use_local:
            model_options = list(self.local_model_names.values())
            self.current_model_map = self.local_model_names
        else:
            model_options = list(self.api_model_names.values())
            self.current_model_map = self.api_model_names
        
        self.model_selector = ctk.CTkOptionMenu(
            model_frame,
            values=model_options,
            width=200,
            command=self.change_model,
            font=("Arial", 11)
        )
        self.model_selector.pack(side="left", fill="x", expand=True)
        self.model_selector.set(model_options[0])  # Default
        
        # Store reverse mapping
        self.model_name_map = {v: k for k, v in self.current_model_map.items()}
        
        # Puter API Option (NEW!)
        puter_frame = ctk.CTkFrame(scrollable_frame, fg_color=("#e0e0e0", "#2b2b2b"))
        puter_frame.pack(padx=10, pady=(10, 5), fill="x")
        
        puter_label = ctk.CTkLabel(
            puter_frame,
            text="🚀 Puter AI Tool:",
            font=("Arial", 11, "bold")
        )
        puter_label.pack(pady=5)
        
        self.open_puter_btn = ctk.CTkButton(
            puter_frame,
            text="Open Multi-Model Comparison",
            command=self.open_puter_tool,
            height=30,
            font=("Arial", 11, "bold"),
            fg_color="#8b5cf6",
            hover_color="#7c3aed"
        )
        self.open_puter_btn.pack(pady=5, padx=10, fill="x")
        
        puter_info = ctk.CTkLabel(
            puter_frame,
            text="✨ Compare Flux, SD3, DALL-E 3 & Gemini\n⚡ Opens in your browser for best speed",
            font=("Arial", 9),
            text_color="gray"
        )
        puter_info.pack(pady=5)
        
        # Steps Selector (NEW!)
        steps_frame = ctk.CTkFrame(scrollable_frame, fg_color="transparent")
        steps_frame.pack(padx=10, pady=(5, 5), fill="x")
        
        steps_label = ctk.CTkLabel(
            steps_frame,
            text="Steps:",
            font=("Arial", 11, "bold")
        )
        steps_label.pack(side="left", padx=(0, 5))
        
        self.steps_var = ctk.IntVar(value=10)
        self.steps_slider = ctk.CTkSlider(
            steps_frame,
            from_=10,
            to=50,
            number_of_steps=8,
            variable=self.steps_var,
            command=self.update_steps_label
        )
        self.steps_slider.pack(side="left", fill="x", expand=True, padx=5)
        
        self.steps_value_label = ctk.CTkLabel(
            steps_frame,
            text="30",
            font=("Arial", 11, "bold"),
            width=35
        )
        self.steps_value_label.pack(side="left")
        
        steps_info = ctk.CTkLabel(
            scrollable_frame,
            text="More steps = better quality but slower (10-20s longer)",
            font=("Arial", 9),
            text_color="gray"
        )
        steps_info.pack(padx=10, pady=(0, 5))
        
        # Prompt section
        prompt_label = ctk.CTkLabel(scrollable_frame, text="Dress Description:", font=("Arial", 12, "bold"))
        prompt_label.pack(pady=(15, 5), padx=10, anchor="w")
        
        self.prompt_textbox = ctk.CTkTextbox(
            scrollable_frame,
            height=100,
            font=("Arial", 12)
        )
        self.prompt_textbox.pack(padx=10, pady=5, fill="x")
        self.prompt_textbox.insert("1.0", "elegant evening dress with flowing silk fabric, off-shoulder design, floor-length gown")
        
        # AI Analyze & Order Button (Local)
        self.ai_expand_btn = ctk.CTkButton(
            scrollable_frame,
            text="✨ Analyse & Order (Local AI)",
            command=self.expand_prompt_with_gemini, # Keeping internal name for compatibility
            height=30,
            font=("Arial", 11, "bold"),
            fg_color="#8b5cf6",
            hover_color="#7c3aed"
        )
        self.ai_expand_btn.pack(padx=10, pady=(0, 10), fill="x")
        
        # Generate button
        self.generate_btn = ctk.CTkButton(
            scrollable_frame,
            text="🎨 Generate Realistic Dress",
            command=self.generate_design,
            height=45,
            font=("Arial", 14, "bold"),
            fg_color=Colors.SUCCESS,
            hover_color=Colors.PRIMARY
        )
        self.generate_btn.pack(padx=10, pady=20, fill="x")
        
        # Settings section
        settings_label = ctk.CTkLabel(scrollable_frame, text="Settings:", font=("Arial", 12, "bold"))
        settings_label.pack(pady=(10, 10), padx=10, anchor="w")
        
        # API Status
        self.status_frame = ctk.CTkFrame(scrollable_frame)
        self.status_frame.pack(padx=10, pady=5, fill="x")
        
        self.status_label = ctk.CTkLabel(
            self.status_frame,
            text="Checking status...",
            font=("Arial", 10),
            wraplength=200  # Prevent expanding the third column
        )
        self.status_label.pack(pady=5)
        
        # Check API status
        self.check_api_status()
        
        # Instructions
        instructions = """
💡 Tips for Best Results:
• Describe the dress style clearly
• No need to mention "person" or "model"
• Dresses will be photorealistic
• Higher steps = better quality
• SDXL gives best results
        """
        
        instructions_label = ctk.CTkLabel(
            scrollable_frame,
            text=instructions,
            font=("Arial", 9),
            justify="left",
            text_color="gray"
        )
        instructions_label.pack(pady=15, padx=10)
    
    def update_steps_label(self, value):
        """Update the steps value label"""
        self.steps_value_label.configure(text=str(int(value)))
    
    def set_preset(self, prompt_text):
        """Set a preset prompt"""
        self.prompt_textbox.delete("1.0", "end")
        self.prompt_textbox.insert("1.0", prompt_text)
    
    def expand_prompt_with_gemini(self):
        """Analyze and order the current prompt locally"""
        base_prompt = self.get_prompt()
        if not base_prompt:
            self.status_label.configure(text="Please enter a description first.", text_color="#ef4444")
            return
            
        print(f"\n✨ LOCAL AI: Analysing & Ordering prompt: '{base_prompt}'")
        self.ai_expand_btn.configure(state="disabled", text="⏳ Analysing...")
        
        # Local analysis is fast enough to run in thread for safety
        def run_analysis():
            try:
                # No network needed! 
                detailed_prompt = prompt.generate_detailed_prompt(base_prompt)
                
                if detailed_prompt.startswith("Error"):
                    self.after(0, lambda: self.status_label.configure(text=f"Error: {detailed_prompt}", text_color="#ef4444"))
                else:
                    self.after(0, lambda: self.set_preset(detailed_prompt))
                    self.after(0, lambda: self.status_label.configure(text="✓ Prompt analysed and ordered locally", text_color="#10b981"))
            except Exception as e:
                print(f"❌ LOCAL ANALYSIS ERROR: {str(e)}")
                self.after(0, lambda: self.status_label.configure(text=f"Analysis error: {str(e)[:50]}...", text_color="#ef4444"))
            finally:
                self.after(0, lambda: self.ai_expand_btn.configure(state="normal", text="✨ Analyse & Order (Local AI)"))
                
        thread = threading.Thread(target=run_analysis, daemon=True)
        thread.start()
    
    def toggle_mode(self):
        """Toggle between local GPU and API mode"""
        use_local = self.mode_switch.get()
        self.api.set_mode(use_local)
        
        # Update model selector
        if use_local:
            model_options = list(self.local_model_names.values())
            self.current_model_map = self.local_model_names
            self.generate_btn.configure(
                fg_color="#10b981",
                hover_color="#059669",
                text="🎨 Generate Realistic Dress (GPU)"
            )
        else:
            model_options = list(self.api_model_names.values())
            self.current_model_map = self.api_model_names
            self.generate_btn.configure(
                fg_color="#3b82f6",
                hover_color="#2563eb",
                text="🎨 Generate Realistic Dress (API)"
            )
        
        self.model_name_map = {v: k for k, v in self.current_model_map.items()}
        self.model_selector.configure(values=model_options)
        self.model_selector.set(model_options[0])
    
    def change_model(self, display_name):
        """Change the AI model"""
        model_name = self.model_name_map.get(display_name)
        if model_name:
            self.api.set_model(model_name)
            print(f"Switched to: {model_name}")
    
    def open_puter_tool(self):
        """Open the Puter AI Comparison tool in browser"""
        try:
            # Get the path to the project root (where puper.html is located)
            # This handles cases where the app is launched from a different CWD
            project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            puper_path = os.path.join(project_root, "puper.html")
            
            if os.path.exists(puper_path):
                webbrowser.open("http://localhost:8081/puper.html")
                print("✓ Opened Puter AI Tool in browser")
            else:
                self.results_panel.show_error(f"puper.html not found at: {puper_path}")
        except Exception as e:
            print(f"Error opening Puter tool: {e}")

    
    def get_prompt(self):
        """Get the current prompt text"""
        return self.prompt_textbox.get("1.0", "end-1c").strip()
        
    def check_api_status(self):
        """Check if API is configured"""
        def check():
            has_gpu = self.api.has_local_gpu()
            has_api = self.api.test_connection()
            
            status_parts = []
            
            if has_gpu:
                status_parts.append("✓ Local GPU: Ready")
            
            if has_api:
                status_parts.append("✓ API: Connected")
            elif not has_gpu:
                status_parts.append("✗ API: Not configured")
            
            status_text = "\n".join(status_parts) if status_parts else "No generation method available"
            
            self.status_label.configure(
                text=status_text,
                text_color=Colors.SUCCESS if (has_gpu or has_api) else Colors.DANGER
            )
        
        thread = threading.Thread(target=check, daemon=True)
        thread.start()
        
    def generate_design(self):
        """Generate realistic dress image"""
        # Get user's description
        user_prompt = self.get_prompt()
        if not user_prompt:
            user_prompt = "elegant evening dress"
        
        # Get number of steps 
        num_steps = self.steps_var.get()
        
        # Create optimized prompt for REALISTIC DRESS ONLY
        full_prompt = (
            f"professional product photography of {user_prompt}, "
            "displayed on dress form, studio lighting, white background, "
            "photorealistic, high detail, commercial fashion photography, "
            "8k, sharp focus, professional quality"
        )
        
        # Strong negative prompt to prevent people/sketches
        negative_prompt = (
            "person, people, human, model, face, body, hands, arms, legs, "
            "sketch, drawing, illustration, cartoon, anime, painting, artwork, "
            "low quality, blurry, distorted, deformed, ugly, watermark"
        )
        
        print(f"\n{'='*60}")
        print(f"Generating REALISTIC DRESS (no person, no sketch)")
        print(f"Prompt: {full_prompt}")
        print(f"Steps: {num_steps}")
        print(f"{'='*60}\n")
        
        # Show loading
        self.results_panel.show_loading()
        
        # Update button text based on mode
        mode_text = "GPU" if self.api.use_local else "API"
        self.generate_btn.configure(
            state="disabled", 
            text=f"⏳ Generating ({mode_text}, {num_steps} steps)..."
        )
        
        # Generate in thread
        def generate():
            try:
                result = None
                
                # Use the local generator with custom steps and negative prompt
                if self.api.use_local and self.api.local_generator:
                    result = self.api.local_generator.generate(
                        prompt=full_prompt,
                        negative_prompt=negative_prompt,
                        num_steps=num_steps,
                        guidance_scale=7.5,
                        width=768,
                        height=768
                    )
                else:
                    # Fall back to API
                    result = self.api.generate_from_sketch(None, full_prompt)
                
                if result:
                    self.after(0, lambda: self.results_panel.show_image(result))
                else:
                    self.after(0, lambda: self.results_panel.show_error(
                        "Generation failed. Check console for details."
                    ))
                    
            except Exception as e:
                print(f"Generation error: {e}")
                import traceback
                traceback.print_exc()
                self.after(0, lambda: self.results_panel.show_error(str(e)))
                
            finally:
                # Restore button text based on current mode
                if self.api.use_local:
                    btn_text = "🎨 Generate Realistic Dress (GPU)"
                else:
                    btn_text = "🎨 Generate Realistic Dress (API)"
                    
                self.after(0, lambda: self.generate_btn.configure(
                    state="normal", 
                    text=btn_text
                ))
        
        thread = threading.Thread(target=generate, daemon=True)
        thread.start()
