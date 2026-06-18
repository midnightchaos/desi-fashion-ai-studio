import torch

print(f"PyTorch version: {torch.__version__}")
print(f"CUDA available: {torch.cuda.is_available()}")

if torch.cuda.is_available():
    print(f"CUDA version: {torch.version.cuda}")
    print(f"GPU: {torch.cuda.get_device_name(0)}")
    print(f"VRAM: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
    print("\n✅ GPU READY!")
else:
    print("\n❌ GPU NOT DETECTED")
    print("Possible issues:")
    print("1. PyTorch installed without CUDA support")
    print("2. NVIDIA drivers not installed/outdated")
    print("3. CUDA toolkit not compatible")