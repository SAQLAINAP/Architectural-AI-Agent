from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))  # Adds project root to path
    
import streamlit as st
import torch
import numpy as np
import cv2
from pathlib import Path

# --- Imports from src ---
from src.generation.infer import generate_plan
from src.estimation.estimator import estimate_materials
from src.compliance.checker import check_compliance
from ui.utils import save_temp_image



st.set_page_config(page_title="Architectural AI Agent", layout="centered")
st.title("AI Floor-Plan Generator + Estimator + Compliance")

# -------------------------------------------------
# 1. Generate Plan
# -------------------------------------------------
st.header("1. Generate Floor Plan")
col1, col2 = st.columns([1, 3])
with col1:
    if st.button("Generate New Plan"):
        with st.spinner("Generating…"):
            plan_np = generate_plan()                     # random noise
            plan_path = save_temp_image(plan_np)
            st.session_state["plan_path"] = plan_path
            st.session_state["plan_np"] = plan_np

if "plan_path" in st.session_state:
    with col2:
        st.image(st.session_state["plan_path"], caption="Generated Plan", width=300)

# -------------------------------------------------
# 2. Material Estimation
# -------------------------------------------------
st.header("2. Material & Cost Estimate")
if "plan_path" in st.session_state:
    floors = st.slider("Number of floors", 1, 5, 1)
    if st.button("Calculate Estimate"):
        with st.spinner("Estimating…"):
            est = estimate_materials(st.session_state["plan_path"], floors)
            st.session_state["estimate"] = est

if "estimate" in st.session_state:
    e = st.session_state["estimate"]
    st.success(f"**Total Cost: {e['total_cost_inr']}**")
    col_a, col_b = st.columns(2)
    with col_a:
        st.metric("Built Area", f"{e['area_sqm']} m²")
        st.metric("Cement", f"{e['cement_bags']} bags")
        st.metric("Steel", f"{e['steel_kg']} kg")
    with col_b:
        st.metric("Bricks", f"{e['bricks']:,}")
        st.metric("Sand", f"{e['sand_cft']} cft")
        st.metric("Aggregate", f"{e['aggregate_cft']} cft")

# -------------------------------------------------
# 3. Compliance Check
# -------------------------------------------------
st.header("3. NBC Compliance Check")
if "plan_path" in st.session_state:
    if st.button("Run Compliance Check"):
        with st.spinner("Checking…"):
            comp = check_compliance(st.session_state["plan_path"])
            st.session_state["compliance"] = comp

if "compliance" in st.session_state:
    c = st.session_state["compliance"]
    if c["pass"]:
        st.success("All checks passed")
    else:
        st.error("Compliance issues found")
        for issue in c["issues"]:
            st.warning(issue)
