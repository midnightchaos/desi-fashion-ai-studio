"""
Automated setup script for FashionAI Studio
"""
import os
import subprocess
import sys

def create_directory_structure():
    """Create all necessary directories"""
    directories = [
        "src/ui",
        "src/api",
        "src/utils",
        "src/models",
        "assets/icons",
        "assets/images",
        "assets/styles",
        "tests",
        "docs",
        "build",
        "dist"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        # Create __init__.py for Python packages
        if directory.startswith("src/"):
            init_file = os.path.join(directory, "__init__.py")
            open(init_file, 'a').close()
    
    print("✅ Directory structure created")

def create_requirements():
    """Create requirements files"""
    requirements = """customtkinter>=5.2.0
Pillow>=10.0.0
requests>=2.31.0
python-dotenv>=1.0.0
numpy>=1.24.0
"""
    
    requirements_dev = """pytest>=7.4.0
black>=23.0.0
flake8>=6.0.0
pyinstaller>=6.0.0
"""
    
    with open("requirements.txt", "w") as f:
        f.write(requirements)
    
    with open("requirements-dev.txt", "w") as f:
        f.write(requirements_dev)
    
    print("✅ Requirements files created")

def create_env_example():
    """Create .env.example"""
    env_content = """HF_API_TOKEN=your_token_here
HF_API_URL=https://api-inference.huggingface.co/models
APP_VERSION=1.0.0
DEBUG=False
"""
    
    with open(".env.example", "w") as f:
        f.write(env_content)
    
    print("✅ .env.example created")

def create_gitignore():
    """Create .gitignore"""
    gitignore = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
dist/
*.egg-info/

# IDE
.vscode/
.idea/
*.swp

# Environment
.env

# OS
.DS_Store
Thumbs.db
"""
    
    with open(".gitignore", "w") as f:
        f.write(gitignore)
    
    print("✅ .gitignore created")

def setup_virtual_environment():
    """Create and setup virtual environment"""
    print("📦 Creating virtual environment...")
    subprocess.run([sys.executable, "-m", "venv", "venv"])
    
    # Determine pip path
    if os.name == 'nt':  # Windows
        pip_path = os.path.join("venv", "Scripts", "pip")
    else:  # Unix/Mac
        pip_path = os.path.join("venv", "bin", "pip")
    
    print("📦 Installing dependencies...")
    subprocess.run([pip_path, "install", "-r", "requirements.txt"])
    
    print("✅ Virtual environment ready")

def main():
    print("🎨 Setting up FashionAI Studio...\n")
    
    create_directory_structure()
    create_requirements()
    create_env_example()
    create_gitignore()
    
    # Ask if user wants to create venv
    response = input("\n📦 Create virtual environment and install dependencies? (y/n): ")
    if response.lower() == 'y':
        setup_virtual_environment()
    
    print("\n✅ Setup complete!")
    print("\n📝 Next steps:")
    print("1. Copy .env.example to .env")
    print("2. Add your HuggingFace API token to .env")
    print("3. Activate virtual environment:")
    if os.name == 'nt':
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("4. Run: python -m src.main")

if __name__ == "__main__":
    main()