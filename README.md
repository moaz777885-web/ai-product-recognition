# AI Product Recognition

Real-time webcam app that recognizes everyday products using a custom-trained
YOLOv8 classification model (transfer learning) and OpenCV.

## Version history

### v3: targeted data for weak classes
- ### v3: targeted data for weak classes
- Added more photos for the weakest classes in v2: `pen`, `background`, `keys`
- Results (see `results/v3`):
  - `keys` 0.85 → 1.00
  - `pen` 0.60 → 0.77
  - `background` 0.65 → 0.70
  - `phone` 0.90 → 1.00 (no more calculator confusion)
- New weak spots found: `headphones` dropped 0.90 → 0.77 (confused with `charger`),
  and `background` is still sometimes predicted as `watch`

### v2: honest evaluation and more variety
- 13 classes: 12 products (`mouse` removed, `watch` added) + background
- **Block split:** consecutive frames stay together, so validation images
  come from different moments than training images
- **Augmentation:** random rotation, zoom and brightness
- Accuracy dropped below 100%, and the confusion matrix showed the real
  weak spots (see `results/v2`):
  - `pen` (60%) often predicted as `book`
  - `background` (65%) sometimes predicted as `watch`
  - `keys` (85%) sometimes predicted as `cup`
  - phone/calculator confusion dropped to 10%
- Live threshold raised to 70%, so uncertain predictions show "Unknown"

### v1: baseline
- 12 classes: 11 products + background, about 40 images per class
- Validation accuracy: 100% (see `results/v1`)
- **Problem:** live testing labelled a phone as "calculator". Burst-captured
  frames were near-identical, so validation images were near-copies of
  training images and the score was misleading.

## How to run
```bash
pip install -r requirements.txt
python app.py
```
Press Q to quit.

## Files
- `collect_images.py`: capture training images from the webcam
- `split_dataset.py`: split data into train and validation
- `train.py`: train the model
- `app.py`: real-time recognition

## Limitations
- Whole-frame classification: small objects like pens are harder to see.
  Hold items close and centered.
- Works best in lighting similar to the training photos.
- Only 12 products. Unseen objects may be mislabeled.
