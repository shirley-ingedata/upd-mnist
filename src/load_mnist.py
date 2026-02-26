from torchvision.datasets import MNIST
from torchvision import transforms

def load_mnist():
    return MNIST(
        root="data",
        train=True,
        download=True,
        transform=transforms.ToTensor()
    )