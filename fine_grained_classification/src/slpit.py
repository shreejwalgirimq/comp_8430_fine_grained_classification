import os
import shutil
import random

def create_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)

def split_dataset(source_dir, output_dir, train_ratio=0.6, val_ratio=0.1):
    """
    Splits dataset into train, val, and test folders.

    Args:
        source_dir (str): Path to raw dataset (class-wise folders)
        output_dir (str): Path where split dataset will be saved
        train_ratio (float): Training split ratio
        val_ratio (float): Validation split ratio
    """

    random.seed(42)  # for reproducibility

    train_dir = os.path.join(output_dir, "train")
    val_dir = os.path.join(output_dir, "val")
    test_dir = os.path.join(output_dir, "test")

    # Create main folders
    for folder in [train_dir, val_dir, test_dir]:
        create_dir(folder)

    # Loop through each class
    for class_name in os.listdir(source_dir):
        class_path = os.path.join(source_dir, class_name)

        if not os.path.isdir(class_path):
            continue

        images = os.listdir(class_path)
        random.shuffle(images)

        total = len(images)
        train_end = int(train_ratio * total)
        val_end = int((train_ratio + val_ratio) * total)

        train_imgs = images[:train_end]
        val_imgs = images[train_end:val_end]
        test_imgs = images[val_end:]

        # Create class folders inside train/val/test
        for folder in [train_dir, val_dir, test_dir]:
            create_dir(os.path.join(folder, class_name))

        # Copy files
        for img in train_imgs:
            shutil.copy(
                os.path.join(class_path, img),
                os.path.join(train_dir, class_name, img)
            )

        for img in val_imgs:
            shutil.copy(
                os.path.join(class_path, img),
                os.path.join(val_dir, class_name, img)
            )

        for img in test_imgs:
            shutil.copy(
                os.path.join(class_path, img),
                os.path.join(test_dir, class_name, img)
            )

        print(f"✅ {class_name}: {len(train_imgs)} train, {len(val_imgs)} val, {len(test_imgs)} test")

    print("\n🎉 Dataset split completed successfully!")


if __name__ == "__main__":
    # 👉 CHANGE THESE PATHS
    source_dir = "data/raw"        # your collected images
    output_dir = "data"            # where train/val/test will be created

    split_dataset(source_dir, output_dir)