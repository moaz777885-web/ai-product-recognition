import os, random, shutil

random.seed(42)
BLOCK = 10   # consecutive frames that stay together

if os.path.exists("dataset"):
    shutil.rmtree("dataset")

for cls in sorted(os.listdir("raw")):
    files = sorted(os.listdir(f"raw/{cls}"))   # timestamp names = capture order
    if not files:
        continue
    blocks = [files[i:i + BLOCK] for i in range(0, len(files), BLOCK)]
    random.shuffle(blocks)
    n_val = max(1, round(len(blocks) * 0.2))

    for b, block in enumerate(blocks):
        folder = "val" if b < n_val else "train"
        os.makedirs(f"dataset/{folder}/{cls}", exist_ok=True)
        for f in block:
            shutil.copy(f"raw/{cls}/{f}", f"dataset/{folder}/{cls}/{f}")

    n_val_imgs = sum(len(x) for x in blocks[:n_val])
    print(cls, "train:", len(files) - n_val_imgs, "val:", n_val_imgs)