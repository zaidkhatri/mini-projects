import numpy as np
import sys

def crop(img, top, bottom, left, right):
    h, w = img.shape[:2]

    if not (0 <= top < bottom <= h and 0 <= left < right <= w):
        raise ValueError(f"Crop values out of bounds for image of size {h} x {w}")
    return img[top:bottom, left:right].copy()

def flip_horizontal(img):
    return img[:, ::-1].copy()

def flip_vertical(img):
    return img[::-1, :].copy()

def to_grayscale(img, method="luminance"):
    

