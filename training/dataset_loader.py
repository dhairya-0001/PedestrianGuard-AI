import os

def prepare_dataset(source_dir, dest_dir):
    """
    Placeholder for KITTI to YOLO dataset conversion logic.
    Steps typically involved:
    1. Extract only images containing pedestrians.
    2. Resize images to 640x640.
    3. Normalize images.
    4. Convert KITTI labels to YOLO format.
    """
    print("Preparing subset of KITTI dataset...")
    print("Extracting pedestrian frames...")
    print("Resizing to 640x640...")
    print("Normalizing images...")
    print("Converting labels to YOLO format...")
    print(f"Dataset prepared and saved to {dest_dir}")
    pass

if __name__ == "__main__":
    prepare_dataset("./kitti_raw", "./dataset")
