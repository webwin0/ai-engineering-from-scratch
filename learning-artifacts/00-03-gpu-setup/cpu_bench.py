import torch
import time

print("===CPU check ====\n")

size = 5000

a = torch.randn(size, size)
b = torch.randn(size, size)



for i in range(2):
  start = time.time()
  _ = a @ b
  cpu_time = time.time() - start
  print(f"CPU matrix multiply ({size}x{size}): {cpu_time:.3f}s")