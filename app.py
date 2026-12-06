import streamlit as st
import pandas as pd
import os
from medgemma import get_triage

st.set_page_config(page_title="MedGemma Triage Assistant", layout="centered")
st.title("Chest X-ray + ECG Triage Assistant")
st.write("Powered by Google MedGemma 2 | For triage support only, not diagnosis")

image_type = st.selectbox("Select Image Type", ["Chest X-ray", "12-Lead ECG"])
uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)

    if st.button("Run Triage"):
        # Save temp file
        os.makedirs("temp", exist_ok=True)
        temp_path = f"temp/{uploaded_file.name}"
        with open(temp_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        with st.spinner("MedGemma is analyzing..."):
            result = get_triage(temp_path, image_type)

        st.subheader("Triage Result")
        if "EMERGENCY" in result.upper():
            st.error(result)
        elif "URGENT" in result.upper():
            st.warning(result)
        else:
            st.success(result)

        # Save to CSV
        new_row = {"Image": uploaded_file.name, "Type": image_type, "Result": result}
        if os.path.exists("results.csv"):
            df = pd.read_csv("results.csv")
            df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        else:
            df = pd.DataFrame([new_row])
        df.to_csv("results.csv", index=False)
        st.download_button("Download Results CSV", df.to_csv(index=False), "results.csv")