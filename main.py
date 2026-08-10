import os
import sys
import pandas as pd
import numpy as np

# Data file paths
RAW_DATA_PATH = "data/telecom_data.csv"
CLEAN_DATA_PATH = "data/processed/cleaned_telecom.csv"

def run_project_pipeline():
    print("==================================================")
    print("🚀 STARTING TELCO USER ANALYTICS WORKFLOW SYSTEM  ")
    print("==================================================")
    
    os.makedirs(os.path.dirname(CLEAN_DATA_PATH), exist_ok=True)
    
    # Read and sanitize telemetry inputs
    if os.path.exists(RAW_DATA_PATH):
        df = pd.read_csv(RAW_DATA_PATH)
        for col in df.select_dtypes(include=[np.number]).columns:
            df[col] = df[col].fillna(df[col].mean())
            
        agg = df.groupby("MSISDN").agg(
            session_frequency=("Bearer Id", "count"),
            session_duration=("Dur. (ms)", "sum"),
            total_dl=("Total DL (Bytes)", "sum"),
            total_ul=("Total UL (Bytes)", "sum"),
            social_media_traffic=("Social Media (Bytes)", "sum"),
            google_traffic=("Google (Bytes)", "sum"),
            youtube_traffic=("Youtube (Bytes)", "sum"),
            netflix_traffic=("Netflix (Bytes)", "sum"),
            gaming_traffic=("Gaming (Bytes)", "sum")
        ).reset_index()
        agg["total_traffic"] = agg["total_dl"] + agg["total_ul"]
        
        # Save the assignment calculations
        agg.to_csv(CLEAN_DATA_PATH, index=False)
        print("🎉 PIPELINE COMPLETED SUCCESSFULLY!")
    else:
        print("❌ Error: data/telecom_data.csv not found.")

if __name__ == "__main__":
    # AUTOMATIC DATA FORCING OVERRIDE (Bypasses terminal locks)
    run_project_pipeline()
    
    if "streamlit" in sys.modules or any("streamlit" in arg for arg in sys.argv):
        import streamlit as st
        import matplotlib.pyplot as plt
