import torch

# 自动选择设备（优先GPU）
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Using device: {device}")  # 检查实际使用的设备
print("可用GPU数量:", torch.cuda.device_count())
print("当前设备:", torch.cuda.current_device())