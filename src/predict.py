import numpy as np
import tensorflow as tf

from PIL import Image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input


# 1. Classes du modèle
CLASSES = [
    "plastic",
    "paper",
    "glass",
    "metal",
    "organic"
]


# 2. Dimensions des images
IMAGE_SIZE = (224, 224)


# 3. Chemin du modèle
MODEL_PATH = "models/waste_model.keras"


# 4. Charger le modèle
model = tf.keras.models.load_model(MODEL_PATH)

#prétraitement de l'image
def preprocess_image(image):

    # Convertir l'image en RGB
    image = image.convert("RGB")

    # Redimensionner l'image
    image = image.resize(IMAGE_SIZE)

    # Convertir en tableau NumPy
    image_array = np.array(image, dtype=np.float32)

    # Ajouter une dimension batch
    image_array = np.expand_dims(image_array, axis=0)

    # Normalisation MobileNetV2
    image_array = preprocess_input(image_array)

    return image_array

#la fonction prédiction:
def predict_waste(image):

    # Préparer l'image
    processed_image = preprocess_image(image)

    # Effectuer la prédiction
    predictions = model.predict(
        processed_image,
        verbose=0
    )[0]

    # Associer les probabilités aux classes
    results = {
        CLASSES[i]: float(predictions[i])
        for i in range(len(CLASSES))
    }

    # Trouver la classe la plus probable
    predicted_index = np.argmax(predictions)

    predicted_class = CLASSES[predicted_index]

    confidence = float(predictions[predicted_index])

    return predicted_class, confidence, results
