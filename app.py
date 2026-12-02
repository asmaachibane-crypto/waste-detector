import gradio as gr
from src.predict import predict_waste

RECOMMENDATIONS = {
    "plastic": (
        "**Déchet en plastique**\n\n"
        "Vérifiez si le plastique est recyclable localement, puis déposez-le dans la filière appropriée."
    ),
    "paper": (
        "**Papier et carton**\n\n"
        "Déposez le papier ou le carton propre et recyclable dans la filière papier/carton."
    ),
    "glass": (
        "**Déchet en verre**\n\n"
        "Déposez les bouteilles et bocaux en verre dans le conteneur de verre approprié."
    ),
    "metal": (
        "**Déchet métallique**\n\n"
        "Orientez ce déchet vers la collecte de métaux ou d'emballages recyclables."
    ),
    "organic": (
        "**Déchet organique**\n\n"
        "Orientez ce déchet biodégradable vers le compost ou la filière des déchets organiques si disponible."
    ),
}

SPOTIFY_CSS = """
body, .gradio-container {
    background-color: #121212 !important;
    color: #FFFFFF !important;
    font-family: 'Circular', 'Inter', 'Helvetica Neue', Arial, sans-serif !important;
}

.spotify-header {
    background: linear-gradient(180deg, #1f3b28 0%, #181818 100%);
    border: 1px solid #282828;
    border-radius: 12px;
    padding: 28px 28px 22px 28px;
    margin-bottom: 16px;
}

.spotify-tag {
    display: inline-block;
    background-color: #1DB954;
    color: #000000;
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    padding: 4px 10px;
    border-radius: 500px;
    margin-bottom: 10px;
}

.spotify-header h1 {
    color: #FFFFFF !important;
    font-size: 2.3rem !important;
    font-weight: 800 !important;
    letter-spacing: -0.8px !important;
    margin: 4px 0 6px 0 !important;
}

.spotify-header p {
    color: #B3B3B3 !important;
    font-size: 0.96rem !important;
    margin: 0 0 14px 0 !important;
}

.category-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}

.category-pill {
    background-color: #282828;
    color: #FFFFFF;
    padding: 6px 14px;
    border-radius: 500px;
    font-size: 0.82rem;
    font-weight: 600;
    border: 1px solid #333333;
}

.spotify-card {
    background-color: #181818 !important;
    border: 1px solid #282828 !important;
    border-radius: 12px !important;
    padding: 16px !important;
}

button.spotify-btn {
    background-color: #1DB954 !important;
    color: #000000 !important;
    font-weight: 700 !important;
    font-size: 0.98rem !important;
    letter-spacing: 0.3px !important;
    border: none !important;
    border-radius: 500px !important;
    padding: 12px 24px !important;
    margin-top: 8px !important;
    transition: background-color 0.15s ease, transform 0.12s ease !important;
}

button.spotify-btn:hover {
    background-color: #1ED760 !important;
    transform: scale(1.015);
}

.result-panel {
    background-color: #121212 !important;
    border: 1px solid #282828 !important;
    border-radius: 10px !important;
    padding: 18px !important;
    margin-top: 10px !important;
}

.result-panel h2 {
    color: #1DB954 !important;
    font-size: 1.08rem !important;
    font-weight: 700 !important;
    margin-top: 10px !important;
}

.result-panel p, .result-panel li {
    color: #E5E5E5 !important;
}
"""

spotify_theme = gr.themes.Base(
    primary_hue="green",
    neutral_hue="zinc",
).set(
    body_background_fill="#121212",
    body_text_color="#FFFFFF",
    block_background_fill="#181818",
    block_border_color="#282828",
    block_label_text_color="#B3B3B3",
    block_title_text_color="#FFFFFF",
)


def classify_image(image):
    if image is None:
        return {}, "**Aucune image importée.** Veuillez d'abord charger une photo de déchet."

    try:
        category, confidence, probabilities = predict_waste(image)

        formatted_results = {
            key: float(value) for key, value in probabilities.items()
        }

        if confidence >= 0.80:
            confidence_level = "Confiance élevée"
        elif confidence >= 0.50:
            confidence_level = "Confiance moyenne"
        else:
            confidence_level = "Confiance faible"

        recommendation = RECOMMENDATIONS[category]

        result_text = (
            f"## Résultat de la prédiction\n\n"
            f"- **Catégorie détectée :** {category.upper()}\n"
            f"- **Confiance :** {confidence * 100:.2f}% ({confidence_level})\n\n"
            f"## Recommandation de tri\n\n"
            f"{recommendation}"
        )

        if confidence < 0.40:
            result_text += (
                "\n\n> **Avertissement :** Le modèle n'est pas assez confiant. "
                "Veuillez importer une autre image avec un meilleur éclairage et une vue plus nette du déchet."
            )

        return formatted_results, result_text

    except Exception as e:
        return {}, f"**Erreur lors de la classification :** {str(e)}"


with gr.Blocks(title="Waste Detector AI", theme=spotify_theme, css=SPOTIFY_CSS) as demo:
    gr.HTML(
        """
        <div class="spotify-header">
            <span class="spotify-tag">Classificateur IA</span>
            <h1>Waste Detector AI</h1>
            <p>Importez une photo de déchet pour identifier sa catégorie et obtenir la recommandation de tri adaptée.</p>
            <div class="category-pills">
                <span class="category-pill">Plastique</span>
                <span class="category-pill">Papier</span>
                <span class="category-pill">Verre</span>
                <span class="category-pill">Métal</span>
                <span class="category-pill">Organique</span>
            </div>
        </div>
        """
    )

    with gr.Row(equal_height=True):
        with gr.Column(scale=1, elem_classes=["spotify-card"]):
            image_input = gr.Image(
                type="pil",
                label="Importer une image de déchet",
                height=340,
            )
            predict_button = gr.Button(
                "Classifier le déchet",
                elem_classes=["spotify-btn"],
            )

        with gr.Column(scale=1, elem_classes=["spotify-card"]):
            prediction_output = gr.Label(
                num_top_classes=5,
                label="Probabilités par classe",
            )
            recommendation_output = gr.Markdown(
                value="*Importez une image puis cliquez sur Classifier le déchet pour afficher le résultat et le conseil de tri.*",
                elem_classes=["result-panel"],
            )

    predict_button.click(
        fn=classify_image,
        inputs=image_input,
        outputs=[prediction_output, recommendation_output],
    )

if __name__ == "__main__":
    demo.launch()