"""
Diagnostic script to check if main.py can be launched properly
"""
import sys
import os
import subprocess

print("=" * 60)
print("  FashionAI Studio - Launch Diagnostic Tool")
print("=" * 60)
print()

# Check 1: Python version
print("1. Checking Python version...")
print(f"   Python: {sys.version}")
print(f"   ✓ Python executable: {sys.executable}")
print()

# Check 2: Working directory
print("2. Checking working directory...")
cwd = os.getcwd()
print(f"   Current directory: {cwd}")
print()

# Check 3: Project structure
print("3. Checking project structure...")
project_root = os.path.dirname(os.path.abspath(__file__))
print(f"   Project root: {project_root}")

required_files = [
    'src/main.py',
    'src/ui/canvas_panel.py',
    'src/ui/results_panel.py',
    'src/ui/controls_panel.py',
    'src/api/huggingface.py'
]

all_files_exist = True
for file in required_files:
    file_path = os.path.join(project_root, file)
    exists = os.path.exists(file_path)
    status = "✓" if exists else "✗"
    print(f"   {status} {file}")
    if not exists:
        all_files_exist = False

print()

# Check 4: Required packages
print("4. Checking required packages...")
required_packages = ['customtkinter', 'PIL', 'requests']

for package in required_packages:
    try:
        __import__(package)
        print(f"   ✓ {package}")
    except ImportError:
        print(f"   ✗ {package} - NOT INSTALLED")
        all_files_exist = False

print()

# Check 5: Test import
print("5. Testing main.py imports...")
main_py_path = os.path.join(project_root, 'src', 'main.py')

if os.path.exists(main_py_path):
    try:
        # Add project root to path
        sys.path.insert(0, project_root)
        
        # Try to import the modules
        from src.ui.canvas_panel import CanvasPanel
        from src.ui.results_panel import ResultsPanel
        from src.ui.controls_panel import ControlsPanel
        from src.api.huggingface import HuggingFaceAPI
        
        print("   ✓ All imports successful!")
    except Exception as e:
        print(f"   ✗ Import error: {e}")
        all_files_exist = False
else:
    print(f"   ✗ main.py not found at {main_py_path}")
    all_files_exist = False

print()

# Check 6: Test launch
print("6. Testing launch method...")
if all_files_exist:
    print("   Attempting to launch main.py...")
    try:
        process = subprocess.Popen(
            [sys.executable, main_py_path],
            cwd=project_root,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        print(f"   ✓ Process started with PID: {process.pid}")
        print("   Waiting 2 seconds to check for errors...")
        
        import time
        time.sleep(2)
        
        # Check if process is still running
        if process.poll() is None:
            print("   ✓ Application is running!")
            print("   Terminating test process...")
            process.terminate()
            process.wait()
            print("   ✓ Test complete!")
        else:
            print("   ✗ Process terminated with errors:")
            stdout, stderr = process.communicate()
            if stderr:
                print(f"   Error output: {stderr.decode()}")
    except Exception as e:
        print(f"   ✗ Launch failed: {e}")
else:
    print("   ⚠ Skipping launch test due to previous errors")

print()
print("=" * 60)
if all_files_exist:
    print("  ✓ All checks passed! Your setup looks good.")
else:
    print("  ✗ Some issues detected. Please fix the errors above.")
print("=" * 60)
