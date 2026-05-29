import subprocess
import sys
from pathlib import Path
import os
import base64

import cv2
import numpy as np

from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    url_for
)

from werkzeug.utils import secure_filename

from tensorflow.keras.models import (
    Sequential,
    model_from_json
)
BASE_DIR = Path(__file__).resolve().parent

UPLOAD_DIR = BASE_DIR / "static" / "uploads"

MODEL_JSON = BASE_DIR / "facialemotionmodel.json"

MODEL_WEIGHTS = BASE_DIR / "facialemotionmodel.h5"

ALLOWED_EXTENSIONS = {
    "jpg",
    "jpeg",
    "png",
    "webp"
}
app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = UPLOAD_DIR

UPLOAD_DIR.mkdir(
    parents=True,
    exist_ok=True
)
def load_emotion_model():

    with open(
        MODEL_JSON,
        "r",
        encoding="utf-8"
    ) as json_file:

        model_json = json_file.read()

    model = model_from_json(
        model_json,
        custom_objects={
            "Sequential": Sequential
        }
    )

    model.load_weights(
        str(MODEL_WEIGHTS)
    )

    return model


model = load_emotion_model()
face_cascade = cv2.CascadeClassifier(
    str(
        Path(cv2.data.haarcascades)
        /
        "haarcascade_frontalface_default.xml"
    )
)

if face_cascade.empty():

    raise RuntimeError(
        "Could not load Haar Cascade."
    )
labels = {

    0: "Angry",

    1: "Disgust",

    2: "Fear",

    3: "Happy",

    4: "Neutral",

    5: "Sad",

    6: "Surprise"

}
def allowed_file(filename):

    return (
        "." in filename
        and
        filename.rsplit(
            ".",
            1
        )[1].lower()
        in
        ALLOWED_EXTENSIONS
    )


def extract_features(image):

    image = np.asarray(
        image,
        dtype=np.float32
    )

    image = image.reshape(
        1,
        48,
        48,
        1
    )

    return image / 255.0
def detect_emotion(image):

    if image is None:
        return None

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    faces = face_cascade.detectMultiScale(
        gray,
        1.3,
        5
    )

    for (x, y, w, h) in faces:

        face = gray[
            y:y+h,
            x:x+w
        ]

        face = cv2.resize(
            face,
            (48, 48)
        )

        pred = model.predict(
            extract_features(face),
            verbose=0
        )

        emotion = labels[
            int(np.argmax(pred))
        ]

        confidence = (
            float(np.max(pred))
            * 100
        )

        cv2.rectangle(
            image,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            image,
            f"{emotion} ({confidence:.1f}%)",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    return image
@app.route(
    "/predict_frame",
    methods=["POST"]
)
def predict_frame():

    data = request.json

    image_data = data["image"]

    image_data = image_data.split(",")[1]

    image_bytes = base64.b64decode(
        image_data
    )

    np_arr = np.frombuffer(
        image_bytes,
        np.uint8
    )

    frame = cv2.imdecode(
        np_arr,
        cv2.IMREAD_COLOR
    )

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    faces = face_cascade.detectMultiScale(
        gray,
        1.3,
        5
    )

    result = {
        "emotion": "No Face",
        "confidence": 0
    }

    for (x, y, w, h) in faces:

        face_img = gray[
            y:y+h,
            x:x+w
        ]

        face_img = cv2.resize(
            face_img,
            (48, 48)
        )

        pred = model.predict(
            extract_features(face_img),
            verbose=0
        )

        result = {

            "emotion":
            labels[
                int(
                    np.argmax(pred)
                )
            ],

            "confidence":
            round(
                float(
                    np.max(pred)
                ) * 100,
                2
            )
        }

        break

    return jsonify(result)
@app.route("/")
def home():

    return render_template(
        "index.html"
    )
@app.route("/predict", methods=["POST"])
def predict():
    uploaded_file = request.files.get("image")
    if not uploaded_file or uploaded_file.filename == "":
        return render_template("index.html", error="Please choose an image first.")

    if not allowed_file(uploaded_file.filename):
        return render_template(
            "index.html",
            error="Only JPG, PNG, JPEG, and WEBP images are supported.",
        )

    filename = secure_filename(uploaded_file.filename)
    input_path = UPLOAD_DIR / filename
    uploaded_file.save(input_path)

    image = cv2.imread(str(input_path))
    processed_image = detect_emotion(image)
    if processed_image is None:
        return render_template("index.html", error="Could not read the uploaded image.")

    output_filename = f"output_{filename}"
    output_path = UPLOAD_DIR / output_filename
    cv2.imwrite(str(output_path), processed_image)

    return render_template(
        "index.html",
        image_path=url_for("static", filename=f"uploads/{output_filename}"),
    )
port = int(os.environ.get("PORT", 7860))

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=port
    )