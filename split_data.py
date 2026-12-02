import os
import shutil
import random

source = "images"

train_images = "dataset/images/train"
val_images = "dataset/images/val"
train_labels = "dataset/labels/train"
val_labels = "dataset/labels/val"

# Get images with labels
files = []

for file in os.listdir(source):
    if file.endswith(".txt"):
        label_path = os.path.join(source, file)

        if os.path.getsize(label_path) > 0:
            files.append(file.replace(".txt", ""))

# Shuffle images
random.shuffle(files)

# 80% training, 20% validation
split = int(len(files) * 0.8)

train = files[:split]
val = files[split:]

# Copy the training files
for file in train:
    shutil.copy(os.path.join(source, file + ".jpg"), train_images)
    shutil.copy(os.path.join(source, file + ".txt"), train_labels)

# Copy the validation files
for file in val:
    shutil.copy(os.path.join(source, file + ".jpg"), val_images)
    shutil.copy(os.path.join(source, file + ".txt"), val_labels)

print("Training images:", len(train))
print("Validation images:", len(val))