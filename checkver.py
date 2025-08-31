import torch

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
boxes = torch.tensor([[0, 0, 10, 10]], dtype=torch.float32).to(device)
print(boxes.device)  # should say: cuda:0
