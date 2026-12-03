import numpy as np
import tensorflow as tf
from PIL import Image

# 1. Classes du modèle
# Note : si le modèle a été entraîné sur Colab sans class_names=CLASSES,
# TensorFlow utilise l'ordre alphabétique :
# CLASSES = ["glass", "metal", "organic", "paper", "plastic"]
CLASSES = [
    "plastic",
    "paper",
    "glass",
    "metal",
    "organic",
]

# 2. Dimensions des images
IMAGE_SIZE = (224, 224)

# 3. Chemin du modèle
MODEL_PATH = "models/waste_model.keras"

# 4. Charger le modèle
model = tf.keras.models.load_model(MODEL_PATH)


# Prétraitement de l'image
def preprocess_image(image):
    # Convertir l'image en RGB
    image = image.convert("RGB")

    # Redimensionner l'image
    image = image.resize(IMAGE_SIZE)

    # Convertir en tableau NumPy (pixels bruts [0, 255], normalisés par le modèle)
    image_array = np.array(image, dtype=np.float32)

    # Ajouter une dimension batch
    image_array = np.expand_dims(image_array, axis=0)

    return image_array


# Fonction de prédiction
def predict_waste(image):
    # Préparer l'image
    processed_image = preprocess_image(image)

    # Effectuer la prédiction
    predictions = model.predict(
        processed_image,
        verbose=0,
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