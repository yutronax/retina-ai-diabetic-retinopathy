from pathlib import Path

from torchvision import datasets, transforms
from torch.utils.data import DataLoader

from src.preprocess import FundusPreprocess


class OrderedImageFolder(datasets.ImageFolder):
    """ImageFolder that preserves the clinically meaningful configured class order."""

    def __init__(self, root: str | Path, class_names: list[str], **kwargs):
        self._class_names = class_names
        super().__init__(root, **kwargs)

    def find_classes(self, directory: str | Path) -> tuple[list[str], dict[str, int]]:
        directory = Path(directory)
        existing = {item.name for item in directory.iterdir() if item.is_dir()}
        expected = set(self._class_names)
        missing = expected - existing
        unexpected = existing - expected
        if missing or unexpected:
            details = []
            if missing:
                details.append(f"eksik={sorted(missing)}")
            if unexpected:
                details.append(f"beklenmeyen={sorted(unexpected)}")
            raise FileNotFoundError(
                f"{directory} sınıf klasörleri config ile uyuşmuyor: {', '.join(details)}"
            )

        classes = list(self._class_names)
        return classes, {name: index for index, name in enumerate(classes)}


def build_transforms(image_size: int, train: bool, preprocess_config: dict | None = None) -> transforms.Compose:
    normalize = transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    preprocessing = FundusPreprocess(preprocess_config)

    if train:
        return transforms.Compose(
            [
                preprocessing,
                transforms.RandomResizedCrop(image_size, scale=(0.85, 1.0)),
                transforms.RandomHorizontalFlip(),
                transforms.RandomRotation(15),
                transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.1),
                transforms.ToTensor(),
                normalize,
            ]
        )

    return transforms.Compose(
        [
            preprocessing,
            transforms.Resize((image_size, image_size)),
            transforms.ToTensor(),
            normalize,
        ]
    )


def build_dataloaders(
    data_dir: str | Path,
    image_size: int,
    batch_size: int,
    num_workers: int,
    class_names: list[str],
    preprocess_config: dict | None = None,
):
    data_dir = Path(data_dir)

    train_ds = OrderedImageFolder(
        data_dir / "train", class_names, transform=build_transforms(image_size, train=True, preprocess_config=preprocess_config)
    )
    val_ds = OrderedImageFolder(
        data_dir / "val", class_names, transform=build_transforms(image_size, train=False, preprocess_config=preprocess_config)
    )
    test_ds = OrderedImageFolder(
        data_dir / "test", class_names, transform=build_transforms(image_size, train=False, preprocess_config=preprocess_config)
    )

    train_loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True, num_workers=num_workers)
    val_loader = DataLoader(val_ds, batch_size=batch_size, shuffle=False, num_workers=num_workers)
    test_loader = DataLoader(test_ds, batch_size=batch_size, shuffle=False, num_workers=num_workers)

    return train_loader, val_loader, test_loader, train_ds.classes
