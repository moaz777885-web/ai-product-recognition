\# AI Product Recognition



Real-time webcam app that recognizes everyday products using a custom-trained

YOLOv8 classification model (transfer learning) and OpenCV.



\## Version history



\### v1: baseline

\- 12 classes: 11 products + background

\- About 40 training images per class

\- Validation accuracy: 100% (see `results/v1`)

\- \*\*Problem:\*\* live testing showed a phone being labelled "calculator".

&#x20; The 100% score was misleading. Frames captured in a burst are almost

&#x20; identical, so validation images were near-copies of training images.



\## How to run

```bash

pip install -r requirements.txt

python app.py

```

Press Q to quit.

