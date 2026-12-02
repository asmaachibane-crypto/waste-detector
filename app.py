# On va utiliser Gradio, une bibliothèque Python qui permet de créer rapidement
# une interface web pour un modèle de Machine Learning.
# L'utilisateur n'aura pas besoin de connaître Python :
# il ouvrira simplement l'application dans son navigateur.
import gradio as gr

from src.predict import predict_waste

# Icônes vectorielles SVG (Symbole de recyclage)
RECYCLE_SVG_HEADER = """
<svg xmlns="http://www.w3.org/2000/svg" width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#16a34a" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;">
  <path d="M7 19H4.815a1.83 1.83 0 0 1-1.57-.881 1.785 1.785 0 0 1-.004-1.784L7.196 9.5"/>
  <path d="M11 19h8.203a1.83 1.83 0 0 0 1.556-.89 1.784 1.784 0 0 0 0-1.775l-1.226-2.12"/>
  <path d="m14 16-3 3 3 3"/>
  <path d="M8.293 13.596 7.196 9.5 3.1 10.598"/>
  <path d="m9.344 5.811 1.093-1.892A1.83 1.83 0 0 1 11.985 3a1.784 1.784 0 0 1 1.546.888l3.943 6.843"/>
  <path d="m13.378 9.633 4.096 1.098 1.097-4.096"/>
</svg>
"""

def get_recycle_badge_svg(stroke_color="#15803d"):
    return f"""
    <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="{stroke_color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-right: 8px; flex-shrink: 0;">
      <path d="M7 19H4.815a1.83 1.83 0 0 1-1.57-.881 1.785 1.785 0 0 1-.004-1.784L7.196 9.5"/>
      <path d="M11 19h8.203a1.83 1.83 0 0 0 1.556-.89 1.784 1.784 0 0 0 0-1.775l-1.226-2.12"/>
      <path d="m14 16-3 3 3 3"/>
      <path d="M8.293 13.596 7.196 9.5 3.1 10.598"/>
      <path d="m9.344 5.811 1.093-1.892A1.83 1.83 0 0 1 11.985 3a1.784 1.784 0 0 1 1.546.888l3.943 6.843"/>
      <path d="m13.378 9.633 4.096 1.098 1.097-4.096"/>
    </svg>
    """

# Créer les recommandations de tri (sans aucun emoji, avec SVG intégré)
RECOMMENDATIONS = {
    "plastic": f"""
    <div class="rec-card rec-yellow">
        <div class="rec-title">{get_recycle_badge_svg("#ca8a04")}<span>Plastic Waste</span></div>
        <p>Place this waste in the appropriate plastic recycling collection, according to local rules.</p>
    </div>
    """,

    "paper": f"""
    <div class="rec-card rec-blue">
        <div class="rec-title">{get_recycle_badge_svg("#0284c7")}<span>Paper and Cardboard</span></div>
        <p>Place clean and recyclable paper or cardboard in the paper recycling collection.</p>
    </div>
    """,

    "glass": f"""
    <div class="rec-card rec-green">
        <div class="rec-title">{get_recycle_badge_svg("#16a34a")}<span>Glass Waste</span></div>
        <p>Place glass bottles and jars in the appropriate glass recycling container.</p>
    </div>
    """,

    "metal": f"""
    <div class="rec-card rec-yellow">
        <div class="rec-title">{get_recycle_badge_svg("#ca8a04")}<span>Metal Waste</span></div>
        <p>Place recyclable metal packaging in the appropriate metal recycling collection.</p>
    </div>
    """,

    "organic": f"""
    <div class="rec-card rec-green">
        <div class="rec-title">{get_recycle_badge_svg("#15803d")}<span>Organic Waste</span></div>
        <p>Place biodegradable food and vegetation waste in an organic waste or composting bin.</p>
    </div>
    """
}

# Créer la fonction qui gère les résultats
def classify_image(image):

    if image is None:
        return {}, '<div class="result-wrapper"><p class="status-msg">Please upload an image first.</p></div>'

    try:

        # Appeler le modèle IA
        category, confidence, probabilities = predict_waste(image)

        # Passer directement les probabilités entre 0 et 1 (gr.Label applique lui-même le * 100)
        formatted_results = {
            key: float(value)
            for key, value in probabilities.items()
        }

        # Récupérer la recommandation
        recommendation = RECOMMENDATIONS[category]

        # Créer le résultat
        result_text = f"""
        <div class="result-wrapper">
            <div class="result-header">
                <h3>Prediction Result</h3>
                <div class="result-badges">
                    <span class="badge-category"><strong>Detected category:</strong> {category.upper()}</span>
                    <span class="badge-confidence"><strong>Confidence:</strong> {confidence * 100:.2f}%</span>
                </div>
            </div>
            <div class="rec-section">
                <div class="rec-section-heading">
                    {get_recycle_badge_svg("#0284c7")}
                    <h4>Recycling Recommendation</h4>
                </div>
                {recommendation}
            </div>
        </div>
        """

        return formatted_results, result_text

    except Exception as error:

        return {}, f'<div class="result-wrapper"><p class="status-msg">Prediction error: {str(error)}</p></div>'


# Thème Gradio personnalisé (Vert, Bleu, Jaune)
custom_theme = gr.themes.Soft(
    primary_hue=gr.themes.colors.emerald,
    secondary_hue=gr.themes.colors.sky,
    neutral_hue=gr.themes.colors.slate,
).set(
    body_background_fill="#f4f9f9",
    block_background_fill="#ffffff",
    block_border_color="#bae6fd",
    block_border_width="1.5px",
    block_radius="14px",
    block_label_background_fill="#e0f2fe",
    block_label_text_color="#0369a1",
    button_primary_background_fill="linear-gradient(135deg, #16a34a 0%, #0284c7 100%)",
    button_primary_background_fill_hover="linear-gradient(135deg, #15803d 0%, #0369a1 100%)",
    button_primary_text_color="#ffffff",
)

# CSS personnalisé pour les cartes, bordures, titres et boutons
CUSTOM_CSS = """
.gradio-container {
    max-width: 1120px !important;
    margin: auto;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* En-tête principal */
.app-header {
    background: linear-gradient(135deg, #ecfdf5 0%, #e0f2fe 65%, #fefce8 100%);
    border: 2px solid #86efac;
    border-top: 5px solid #16a34a;
    border-radius: 16px;
    padding: 24px 28px;
    margin-bottom: 18px;
    box-shadow: 0 4px 14px rgba(2, 132, 199, 0.08);
}

.app-header-title {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 8px;
}

.app-header-title h1 {
    margin: 0 !important;
    font-size: 1.95rem !important;
    font-weight: 800 !important;
    background: linear-gradient(90deg, #15803d, #0284c7);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.app-header-subtitle {
    margin: 0 0 12px 0 !important;
    font-size: 1.05rem !important;
    font-weight: 600 !important;
    color: #0369a1 !important;
}

.app-header-desc {
    margin: 0;
    color: #334155 !important;
    font-size: 0.95rem;
    line-height: 1.5;
}

.category-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 14px;
}

.pill {
    padding: 4px 12px;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 600;
}

.pill-yellow {
    background-color: #fef9c3;
    color: #854d0e !important;
    border: 1px solid #fde047;
}

.pill-blue {
    background-color: #e0f2fe;
    color: #075985 !important;
    border: 1px solid #7dd3fc;
}

.pill-green {
    background-color: #dcfce7;
    color: #166534 !important;
    border: 1px solid #86efac;
}

/* Bouton principal */
button.primary {
    border: none !important;
    border-bottom: 3px solid #eab308 !important;
    font-weight: 700 !important;
    letter-spacing: 0.3px;
    border-radius: 10px !important;
    transition: transform 0.15s ease, box-shadow 0.15s ease !important;
}

button.primary:hover {
    transform: translateY(-1px);
    box-shadow: 0 6px 16px rgba(22, 163, 74, 0.25) !important;
}

/* Conteneur de résultats et recommandations */
.result-wrapper {
    background: #ffffff;
    border: 1.5px solid #bae6fd;
    border-radius: 12px;
    padding: 18px;
    margin-top: 6px;
}

.status-msg {
    margin: 0;
    color: #1e293b !important;
    font-size: 0.95rem;
}

.result-header h3 {
    margin: 0 0 12px 0 !important;
    color: #0f172a !important;
    font-size: 1.15rem;
    border-bottom: 2px solid #fef08a;
    padding-bottom: 6px;
}

.result-badges {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 16px;
}

.badge-category,
.badge-category strong {
    background: #dcfce7;
    color: #14532d !important;
    border-color: #4ade80;
}

.badge-category {
    border: 1px solid #4ade80;
    padding: 6px 12px;
    border-radius: 8px;
    font-size: 0.92rem;
}

.badge-confidence,
.badge-confidence strong {
    background: #e0f2fe;
    color: #0c4a6e !important;
    border-color: #38bdf8;
}

.badge-confidence {
    border: 1px solid #38bdf8;
    padding: 6px 12px;
    border-radius: 8px;
    font-size: 0.92rem;
}

.rec-section-heading {
    display: flex;
    align-items: center;
    margin-bottom: 10px;
}

.rec-section-heading h4 {
    margin: 0 !important;
    color: #0369a1 !important;
    font-size: 1.05rem;
}

/* Cartes de recommandation par couleur (Vert / Jaune / Bleu) */
.rec-card {
    border-radius: 10px;
    padding: 14px 16px;
    border-left: 5px solid;
}

.rec-card p {
    margin: 6px 0 0 0;
    color: #1e293b !important;
    font-size: 0.94rem;
    line-height: 1.45;
}

.rec-title {
    display: flex;
    align-items: center;
    font-weight: 700;
    font-size: 1rem;
}

.rec-green {
    background-color: #f0fdf4;
    border-color: #16a34a;
}

.rec-green .rec-title span {
    color: #14532d !important;
}

.rec-blue {
    background-color: #f0f9ff;
    border-color: #0284c7;
}

.rec-blue .rec-title span {
    color: #0c4a6e !important;
}

.rec-yellow {
    background-color: #fefce8;
    border-color: #eab308;
}

.rec-yellow .rec-title span {
    color: #713f12 !important;
}

/* Pied de page */
.app-footer {
    margin-top: 18px;
    padding: 14px 20px;
    border-top: 2px solid #bae6fd;
    background: #f8fafc;
    border-radius: 10px;
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 8px;
    color: #475569 !important;
    font-size: 0.88rem;
}

.app-footer span,
.app-footer strong {
    color: #475569 !important;
}
"""

# Construire l'interface Gradio
with gr.Blocks(
    title="Waste Detector AI",
    theme=custom_theme,
    css=CUSTOM_CSS
) as demo:

    gr.HTML(
        f"""
        <div class="app-header">
            <div class="app-header-title">
                {RECYCLE_SVG_HEADER}
                <h1>Waste Detector AI</h1>
            </div>
            <div class="app-header-subtitle">Intelligent Waste Classification System</div>
            <p class="app-header-desc">
                Upload an image of waste and let our AI model identify its category.
                Our system recognizes five sorting streams:
            </p>
            <div class="category-pills">
                <span class="pill pill-yellow">Plastic</span>
                <span class="pill pill-blue">Paper</span>
                <span class="pill pill-green">Glass</span>
                <span class="pill pill-yellow">Metal</span>
                <span class="pill pill-green">Organic</span>
            </div>
        </div>
        """
    )

    with gr.Row():

        with gr.Column():

            image_input = gr.Image(
                type="pil",
                label="Upload Waste Image"
            )

            predict_button = gr.Button(
                "Classify Waste",
                variant="primary"
            )

        with gr.Column():

            prediction_output = gr.Label(
                label="Classification Probabilities",
                num_top_classes=5
            )

            recommendation_output = gr.HTML(
                label="Recycling Recommendation"
            )

    predict_button.click(
        fn=classify_image,
        inputs=image_input,
        outputs=[
            prediction_output,
            recommendation_output
        ]
    )

    gr.HTML(
        """
        <div class="app-footer">
            <span>Developed as a student Computer Vision project.</span>
            <span><strong>Model:</strong> MobileNetV2 Transfer Learning</span>
        </div>
        """
    )


if __name__ == "__main__":

    demo.launch()