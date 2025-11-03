import cv2
import numpy as np

NBC_RULES = {
    "min_room_area": 9.5,          # sqm
    "setback_front": 3.0,          # m
    "setback_side": 1.5,           # m
    "max_ground_coverage": 0.40    # 40%
}

def check_compliance(plan_path: str):
    img = cv2.imread(plan_path, cv2.IMREAD_GRAYSCALE)
    h, w = img.shape
    pixel_per_meter = 256 / 25.6          # 256px = 25.6 m

    built_px = cv2.countNonZero(img)
    total_area_sqm = (w / pixel_per_meter) * (h / pixel_per_meter)
    built_area_sqm = (built_px / (w*h)) * total_area_sqm

    # Simple proxy checks
    issues = []
    if built_area_sqm / total_area_sqm > NBC_RULES["max_ground_coverage"]:
        issues.append(f"Ground coverage {built_area_sqm/total_area_sqm:.1%} > 40%")

    # Room size (contour area)
    contours, _ = cv2.findContours(img, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for c in contours:
        area_px = cv2.contourArea(c)
        area_sqm = (area_px / (w*h)) * total_area_sqm
        if area_sqm < NBC_RULES["min_room_area"]:
            issues.append(f"Room {area_sqm:.1f} sqm < 9.5 sqm")

    return {"pass": len(issues) == 0, "issues": issues}
