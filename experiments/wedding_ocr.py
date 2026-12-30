"""Offline prototype; not invoked by the production web server.
Install in an isolated Python environment: paddlepaddle, paddleocr==2.10.0, opencv-python.
Run: python wedding_ocr.py image.jpg
"""
import argparse
import json
from pathlib import Path
import cv2
import numpy as np
from paddleocr import PaddleOCR

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("image")
    parser.add_argument("--region", nargs=4, type=float, metavar=("X0","Y0","X1","Y1"))
    args = parser.parse_args()
    original = cv2.imread(args.image)
    if original is None:
        raise ValueError("Cannot decode image")
    h,w = original.shape[:2]
    x0,y0,x1,y1 = (0,0,w,h)
    if args.region:
        a,b,c,d = args.region
        if not (0 <= a < c <= 1 and 0 <= b < d <= 1):
            raise ValueError("Region must be normalized to 0..1")
        x0,y0,x1,y1 = int(a*w),int(b*h),int(c*w),int(d*h)
    crop = original[y0:y1,x0:x1]
    engine = PaddleOCR(use_angle_cls=True, lang="vi", use_gpu=False, show_log=False)
    result = engine.ocr(crop, cls=True)
    records=[]
    for page in result or []:
        for box, (label, confidence) in page or []:
            points = np.asarray(box, dtype=np.float32) + [x0,y0]
            records.append({"text":label,"confidence":float(confidence),"polygon":points.tolist()})
    # Preview only: user must confirm the text regions before removal.
    mask = np.zeros((h,w), np.uint8)
    for record in records:
        cv2.fillPoly(mask,[np.rint(record["polygon"]).astype(np.int32)],255)
    preview=original.copy()
    for record in records:
        cv2.polylines(preview,[np.rint(record["polygon"]).astype(np.int32)],True,(0,255,0),2)
    stem=Path(args.image).stem
    cv2.imwrite(stem+"-regions.png",preview)
    Path(stem+"-ocr.json").write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding="utf-8")
    # Candidate mask for a separate, explicitly confirmed inpainting step.
    cv2.imwrite(stem+"-mask.png",mask)
    print(json.dumps(records,ensure_ascii=False))

if __name__ == "__main__":
    main()
