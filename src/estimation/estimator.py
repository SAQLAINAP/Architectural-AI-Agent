import cv2
import numpy as np

# ---- Simple area-based estimator (expand later) ----
RATES = {
    "cement": 350,      # ₹/50 kg bag
    "steel": 58,        # ₹/kg
    "bricks": 8,        # ₹/brick
    "sand": 45,         # ₹/cft
    "aggregate": 35     # ₹/cft
}

def estimate_materials(plan_img_path: str, floors: int = 1):
    """plan_img_path → binary floor-plan (white = built)"""
    img = cv2.imread(plan_img_path, cv2.IMREAD_GRAYSCALE)
    built_px = cv2.countNonZero(img)                # white = built area
    total_px = img.shape[0] * img.shape[1]
    built_area_sqm = (built_px / total_px) * (256 * 0.1) ** 2   # 256px = 25.6 m → 0.1 m/px

    # Very rough quantities (per sqm)
    cement_bags = built_area_sqm * 0.4 * floors
    steel_kg = built_area_sqm * 4 * floors
    bricks = built_area_sqm * 500 * floors
    sand_cft = built_area_sqm * 1.5 * floors
    agg_cft = built_area_sqm * 2.0 * floors

    cost = (cement_bags * RATES["cement"] +
            steel_kg * RATES["steel"] +
            bricks * RATES["bricks"] +
            sand_cft * RATES["sand"] +
            agg_cft * RATES["aggregate"])

    return {
        "area_sqm": round(built_area_sqm, 2),
        "floors": floors,
        "cement_bags": round(cement_bags, 1),
        "steel_kg": round(steel_kg, 1),
        "bricks": round(bricks),
        "sand_cft": round(sand_cft, 1),
        "aggregate_cft": round(agg_cft, 1),
        "total_cost_inr": f"₹{int(cost):,}"
    }
