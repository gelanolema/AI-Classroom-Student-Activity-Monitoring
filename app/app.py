
from pathlib import Path

import streamlit as st
import pandas as pd
from PIL import Image
from ultralytics import YOLO


# Project paths
ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "models" / "classroom_activity_yolov8n.pt"

# Page configuration
st.set_page_config(
    page_title="Classroom Student Activity Monitoring",
    page_icon="🎓",
    layout="wide"
)

# Custom design
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.title {
    color: #173b70;
    font-size: 32px;
    font-weight: 800;
}
.subtitle {
    color: #52647a;
    font-size: 16px;
}
.stButton button {
    background-color: #2457a7;
    color: white;
    border-radius: 8px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_model():
    return YOLO(str(MODEL_PATH))


# Header
st.markdown(
    '<div class="title">🎓 Classroom Student Activity Monitoring</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Computer Vision and Machine Learning Based Student Activity Detection</div>',
    unsafe_allow_html=True
)

st.divider()

# Sidebar
st.sidebar.title("⚙️ Settings")
confidence = st.sidebar.slider(
    "Detection Confidence",
    min_value=0.10,
    max_value=0.90,
    value=0.25,
    step=0.05
)

st.sidebar.info(
    "This application uses a trained YOLOv8n model "
    "to detect visible classroom activities."
)

# Check model
if not MODEL_PATH.exists():
    st.error(f"Model file not found: {MODEL_PATH}")
    st.stop()

# Image upload
st.subheader("📷 Upload Classroom Image")

uploaded_file = st.file_uploader(
    "Choose a classroom image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Original Image**")
        st.image(image, width="stretch")

    if st.button("🔍 Detect Student Activities", type="primary"):

        with st.spinner("Loading model and detecting activities..."):

            try:
                model = load_model()

                results = model.predict(
                    source=image,
                    conf=confidence,
                    verbose=False
                )

                result = results[0]

                # Display annotated image
                annotated_image = result.plot()
                annotated_image = annotated_image[:, :, ::-1]

                with col2:
                    st.markdown("**Detection Results**")
                    st.image(
                        annotated_image,
                        width="stretch"
                    )

                st.divider()
                st.subheader("📊 Activity Detection Summary")

                detection_data = []

                if result.boxes is not None and len(result.boxes) > 0:

                    class_ids = result.boxes.cls.cpu().numpy()
                    scores = result.boxes.conf.cpu().numpy()

                    for class_id, score in zip(class_ids, scores):
                        class_name = result.names[int(class_id)]

                        detection_data.append({
                            "Activity": class_name,
                            "Confidence": round(float(score), 3)
                        })

                if detection_data:

                    df = pd.DataFrame(detection_data)

                    counts = df["Activity"].value_counts()

                    metric_cols = st.columns(len(counts))

                    for col, (activity, count) in zip(
                        metric_cols, counts.items()
                    ):
                        col.metric(activity, int(count))

                    st.markdown("**Detailed Detection Results**")

                    df["Confidence"] = df["Confidence"].map(
                        lambda x: f"{x * 100:.1f}%"
                    )

                    st.dataframe(
                        df,
                        width="stretch",
                        hide_index=True
                    )

                    st.success(
                        f"Detection completed: {len(detection_data)} "
                        "student activity detections."
                    )

                else:
                    st.warning(
                        "No student activities detected. "
                        "Try another image or adjust confidence."
                    )

            except Exception as error:
                st.error(f"Prediction error: {error}")

else:
    st.info("Please upload a classroom image to begin detection.")

st.divider()

st.caption(
    "AI Classroom Monitoring | YOLOv8n | "
    "Academic Project - Bule Hora University"
)
