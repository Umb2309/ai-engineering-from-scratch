import torch

print("PyTorch version:", torch.__version__)
print("CUDA (NVIDIA GPU) available:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("GPU name:", torch.cuda.get_device_name(0))
    memory_gb = torch.cuda.get_device_properties(0).total_memory / 1e9
    print(f"GPU memory: {memory_gb:.1f} GB")
else:
    print("No CUDA GPU found, so PyTorch will use the CPU.")

print("MPS (Apple GPU) available:", torch.backends.mps.is_available())