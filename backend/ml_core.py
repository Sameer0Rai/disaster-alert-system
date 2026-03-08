# ==========================================
# Imports
# ==========================================
import os
import pickle
import numpy as np
import textwrap
from io import BytesIO
from PIL import Image

from dotenv import load_dotenv

load_dotenv()
import tensorflow as tf

from keras.models import load_model
from keras.preprocessing.sequence import pad_sequences
from keras.preprocessing import image as keras_image
from keras.applications.resnet50 import preprocess_input

from google import genai

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


# ==========================================
# Paths
# ==========================================

BASE_DIR = "models"

TEXT_MODEL_PATH = f"{BASE_DIR}/disaster_tweet_model.keras"
TOKENIZER_PATH = f"{BASE_DIR}/tokenizer_disaster.pkl"
IMAGE_MODEL_PATH = f"{BASE_DIR}/best_resnet50_model.keras"

MAX_LEN = 40
IMG_SIZE = (224, 224)

CLASS_NAMES = [
    "Damaged_Infrastructure",
    "Fire_Disaster",
    "Human_Damage",
    "Land_Disaster",
    "Non_Damage",
    "Water_Disaster",
]


# ==========================================
# Load tokenizer + text model
# ==========================================

with open(TOKENIZER_PATH, "rb") as f:
    tokenizer = pickle.load(f)

text_model = load_model(TEXT_MODEL_PATH, compile=False)


# ==========================================
# Helper functions
# ==========================================

def clean_text_for_inference(text: str) -> str:
    return text.strip().lower()


def predict_disaster_from_text(caption: str, threshold: float = 0.4):

    cleaned = clean_text_for_inference(caption)

    seq = tokenizer.texts_to_sequences([cleaned])

    pad = pad_sequences(
        seq,
        maxlen=MAX_LEN,
        padding="post",
        truncating="post"
    )

    prob = float(text_model.predict(pad, verbose=0)[0][0])

    label = "disaster" if prob >= threshold else "not_disaster"

    return prob >= threshold, label, prob


# ==========================================
# Image preprocessing
# ==========================================

from io import BytesIO
from PIL import Image

def load_and_preprocess_image(img_source):

    # convert SpooledTemporaryFile -> BytesIO
    if hasattr(img_source, "read"):
        img_bytes = img_source.read()
        img_source = BytesIO(img_bytes)

    img = Image.open(img_source).convert("RGB")
    img = img.resize(IMG_SIZE)

    arr = np.array(img)
    arr = np.expand_dims(arr, axis=0)
    arr = preprocess_input(arr)

    return arr
# ==========================================
# Load image model
# ==========================================

def load_image_model():

    try:
        model = load_model(IMAGE_MODEL_PATH, compile=False)
        return model
    except Exception:

        alt = IMAGE_MODEL_PATH.replace(".keras", ".h5")

        model = load_model(alt, compile=False)

        return model


image_model = load_image_model()


# ==========================================
# Image prediction
# ==========================================

def predict_disaster_type_from_image(img_source):

    img = load_and_preprocess_image(img_source)

    probs = image_model.predict(img, verbose=0)[0]

    idx = int(np.argmax(probs))

    return CLASS_NAMES[idx], float(probs[idx])


# ==========================================
# Combined classifier
# ==========================================

def classify_post(caption, img_source, text_threshold=0.5):

    result = {}

    is_dis, lbl, prob = predict_disaster_from_text(
        caption,
        threshold=text_threshold
    )

    result["caption"] = caption
    result["text_label"] = lbl
    result["text_disaster_prob"] = prob

    if not is_dis:

        result["is_disaster"] = False
        result["image_used"] = False
        result["disaster_type"] = None
        result["image_confidence"] = None

        return result

    d_type, conf = predict_disaster_type_from_image(img_source)

    result["is_disaster"] = True
    result["image_used"] = True
    result["disaster_type"] = d_type
    result["image_confidence"] = conf

    return result


# ==========================================
# Gemini helper
# ==========================================

def get_gemini_client():

    key = os.environ.get("GEMINI_API_KEY")

    if not key:
        raise RuntimeError("Set GEMINI_API_KEY in your environment.")

    return genai.Client(api_key=key)


def generate_disaster_report(result, location, reporter, contact, notes):

    if not result["is_disaster"]:
        return "This post is NOT classified as a disaster."

    prompt = f"""
Write an official disaster incident report email.

Caption: {result['caption']}
Text model: {result['text_label']} ({result['text_disaster_prob']:.4f})
Image model type: {result['disaster_type']}
Image confidence: {result['image_confidence']:.4f}

Location: {location}
Reporter: {reporter}
Contact: {contact}
Notes: {notes}

The tone must be formal and request urgent response.
"""

    client = get_gemini_client()

    r = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return r.text


# ==========================================
# PDF generation
# ==========================================

def create_report_pdf(text: str):

    buffer = BytesIO()

    c = canvas.Canvas(buffer, pagesize=A4)

    width, height = A4

    x, y = 50, height - 50

    lh = 14

    c.setFont("Helvetica", 11)

    for para in text.split("\n"):

        for line in textwrap.wrap(para, width=90):

            if y < 60:
                c.showPage()
                c.setFont("Helvetica", 11)
                y = height - 60

            c.drawString(x, y, line)

            y -= lh

        y -= lh

    c.save()

    return buffer.getvalue()