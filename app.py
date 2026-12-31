
import streamlit as st
import joblib
from pathlib import Path

# 1. Configure the application
st.set_page_config(
    page_title="SMS Spam Detector",
    page_icon="🛡️",
    layout="centered"
)

# 2. Load the trained model
MODEL_PATH = Path(__file__).parent / "models" / "spam_detector.pkl"
model = joblib.load(MODEL_PATH)

# 3. Application interface
st.title("🛡️ SMS Spam Detector")
st.write("Enter a message to check whether it looks like spam or legitimate SMS.")

message = st.text_area(
    "Your SMS message",
    placeholder="Paste your SMS message here..."
)

# 4. Make a prediction
if st.button("Analyze Message", type="primary"):

    if not message.strip():
        st.warning("Please enter a message first.")

    else:
        prediction = model.predict([message])[0]
        probabilities = model.predict_proba([message])[0]

        classes = model.classes_
        confidence = probabilities[list(classes).index(prediction)]

        if prediction == "spam":
            st.error("⚠️ This message looks like SPAM.")
        else:
            st.success("✅ This message looks like HAM (legitimate).")

        st.write(f"Prediction confidence: {confidence:.2%}")

        st.caption(
            "This is a machine-learning prediction, not a guarantee "
            "that a message is safe or fraudulent."
        )

st.divider()
st.caption("Built with Python, Scikit-learn and Streamlit.")
