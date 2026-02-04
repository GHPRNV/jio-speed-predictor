# ==========================================
# STEP 2: THE APP CODE (Save as app.py)
# ==========================================

import streamlit as st
import pandas as pd
import pickle

# 1. Page Setup
st.set_page_config(page_title="JIO Speed Predictor", page_icon="📶")

st.title("📶 JIO 4G Speed Predictor")
st.markdown("### AI-Powered Internet Speed Estimator for Karnataka")
st.write("Enter your signal details below to predict your internet speed.")

# 2. Load the Trained Model
@st.cache_resource
def load_model():
    try:
        with open('jio_speed_model.pkl', 'rb') as f:
            return pickle.load(f)
    except FileNotFoundError:
        st.error("⚠️ Model file not found! Make sure 'jio_speed_model.pkl' is in the same folder.")
        return None

model = load_model()

# 3. User Inputs (Sidebar)
st.sidebar.header("Configure Signal")

# Signal Strength Slider
# -50 dBm is excellent, -112 dBm is dead zone
signal = st.sidebar.slider("Signal Strength (dBm)", -115, -50, -85)

# Test Type (Download or Upload)
type_option = st.sidebar.radio("Activity Type", ["Download (Streaming/Browsing)", "Upload (Sending Files/Zoom)"])
is_download = 1 if "Download" in type_option else 0

# 4. Make Prediction
if st.button("Predict Speed 🚀"):
    if model:
        # Prepare input for the model
        input_data = pd.DataFrame([[signal, is_download]], columns=['signal_strength', 'is_download'])
        
        # Get prediction
        prediction_kbps = model.predict(input_data)[0]
        prediction_mbps = prediction_kbps / 1000  # Convert to Mbps
        
        # Display Result
        st.divider()
        st.subheader(f"Predicted Speed: {prediction_mbps:.2f} Mbps")
        
        # Add a visual gauge/interpretation
        if prediction_mbps > 15:
            st.success("🌟 Excellent! Good for 4K Streaming.")
        elif prediction_mbps > 5:
            st.info("✅ Good. Fine for HD Video and browsing.")
        else:
            st.warning("⚠️ Weak. Expect buffering and slow loads.")
            
        st.caption(f"Raw Prediction: {int(prediction_kbps)} Kbps")