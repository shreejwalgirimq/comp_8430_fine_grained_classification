from torchvision import datasets, transforms
from torch.utils.data import DataLoader

def get_dataloaders(data_dir):
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor()
    ])

    train = datasets.ImageFolder(f"{data_dir}/train", transform=transform)
    val = datasets.ImageFolder(f"{data_dir}/val", transform=transform)
    test = datasets.ImageFolder(f"{data_dir}/test", transform=transform)

    train_loader = DataLoader(train, batch_size=32, shuffle=True)
    val_loader = DataLoader(val, batch_size=32)
    test_loader = DataLoader(test, batch_size=32)

    return train_loader, val_loader, test_loader, len(train.classes)