"""
Cleanup script - Remove Replicate dependencies and backup old files
"""
import os
import shutil
from pathlib import Path

def backup_file(filepath):
    """Backup a file before modifying"""
    if os.path.exists(filepath):
        backup_path = filepath + '.backup'
        shutil.copy2(filepath, backup_path)
        print(f"✓ Backed up: {filepath}")
        return True
    return False

def main():
    print("=" * 60)
    print("FASHION AI STUDIO - CLEANUP SCRIPT")
    print("=" * 60)
    print("\nThis script will:")
    print("1. Backup your current files")
    print("2. Replace with cleaned versions (no Replicate)")
    print("3. Update requirements.txt")
    print()
    
    response = input("Continue? (y/n): ").lower()
    if response != 'y':
        print("Cancelled.")
        return
    
    print("\n" + "=" * 60)
    print("STEP 1: Backing up files...")
    print("=" * 60)
    
    # Backup important files
    files_to_backup = [
        "src/api/huggingface.py",
        "requirements.txt",
    ]
    
    for file in files_to_backup:
        if backup_file(file):
            print(f"  ✓ {file} -> {file}.backup")
    
    print("\n" + "=" * 60)
    print("STEP 2: Replacing with clean versions...")
    print("=" * 60)
    
    # Replace huggingface.py
    if os.path.exists("src/api/huggingface_clean.py"):
        shutil.copy2("src/api/huggingface_clean.py", "src/api/huggingface.py")
        print("  ✓ Updated src/api/huggingface.py (no Replicate)")
    
    # Replace requirements.txt
    if os.path.exists("requirements_clean.txt"):
        shutil.copy2("requirements_clean.txt", "requirements.txt")
        print("  ✓ Updated requirements.txt (removed replicate)")
    
    print("\n" + "=" * 60)
    print("STEP 3: Checking dependencies...")
    print("=" * 60)
    
    # Check if replicate is still installed
    try:
        import replicate
        print("  ⚠ Warning: 'replicate' package still installed")
        print("  Run: pip uninstall replicate")
    except ImportError:
        print("  ✓ replicate package not found (good!)")
    
    print("\n" + "=" * 60)
    print("CLEANUP COMPLETE!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Review the changes")
    print("2. Run: pip install -r requirements.txt")
    print("3. Remove REPLICATE_API_TOKEN from .env (if present)")
    print("4. Test the app: python src/main.py")
    print("\nYour old files are backed up with .backup extension")
    print()

if __name__ == "__main__":
    main()
