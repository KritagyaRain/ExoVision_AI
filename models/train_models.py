import os


class ExoplanetClassifier:
    """Optional ML model loader used by the Streamlit app."""

    def __init__(self):
        self.models_loaded = False
        self.xgb_model = None
        self.cnn_model = None

    def load_models(self):
        xgb_path = os.path.join("models", "xgb_model.pkl")
        cnn_path = os.path.join("models", "cnn_model.h5")
        if not os.path.exists(xgb_path) or not os.path.exists(cnn_path):
            raise FileNotFoundError("Pre-trained model files are not available.")
        self.models_loaded = True
