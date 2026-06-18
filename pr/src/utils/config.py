"""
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
            f.write(f"{key.upper()}={value}\n")
