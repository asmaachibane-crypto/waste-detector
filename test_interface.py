import gradio as gr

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


def fake_prediction(image):

    if image is None:
        return {}, "Please upload an image."

    results = {
        "plastic": 0.91,
        "paper": 0.02,
        "glass": 0.03,
        "metal": 0.01,
        "organic": 0.03
    }

    recommendation = f"""
    <div class="result-wrapper">
        <div class="result-header">
            <h3>Prediction Result</h3>
            <div class="result-badges">
                <span class="badge-category"><strong>Detected category:</strong> PLASTIC</span>
                <span class="badge-confidence"><strong>Confidence:</strong> 91%</span>
            </div>
        </div>
        <div class="rec-section">
            <div class="rec-section-heading">
                {get_recycle_badge_svg("#0284c7")}
                <h4>Recycling Recommendation</h4>
            </div>
            <div class="rec-card rec-yellow">
                <div class="rec-title">{get_recycle_badge_svg("#ca8a04")}<span>Plastic Waste</span></div>
                <p>Place this waste in the appropriate plastic recycling collection.</p>
            </div>
        </div>
    </div>
    """

    # gr.Label attend des valeurs entre 0 et 1 (il applique lui-même le * 100)
    return results, recommendation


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

CUSTOM_CSS = """
.gradio-container {
    max-width: 1120px !important;
    margin: auto;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

.app-header {
    background: linear-gradient(135deg, #ecfdf5 0%, #e0f2fe 65%, #fefce8 100%);
    border: 2px solid #86efac;
    border-top: 5px solid #16a34a;
    border-radius: 16px;
    padding: 22px 26px;
    margin-bottom: 18px;
    box-shadow: 0 4px 14px rgba(2, 132, 199, 0.08);
}

.app-header-title {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 6px;
}

.app-header-title h1 {
    margin: 0 !important;
    font-size: 1.9rem !important;
    font-weight: 800 !important;
    background: linear-gradient(90deg, #15803d, #0284c7);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.app-header-subtitle {
    margin: 0 !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
    color: #0369a1 !important;
}

button.primary {
    border: none !important;
    border-bottom: 3px solid #eab308 !important;
    font-weight: 700 !important;
    border-radius: 10px !important;
    transition: transform 0.15s ease, box-shadow 0.15s ease !important;
}

button.primary:hover {
    transform: translateY(-1px);
    box-shadow: 0 6px 16px rgba(22, 163, 74, 0.25) !important;
}

.result-wrapper {
    background: #ffffff;
    border: 1.5px solid #bae6fd;
    border-radius: 12px;
    padding: 18px;
    margin-top: 6px;
}

.result-header h3 {
    margin: 0 0 12px 0 !important;
    color: #0f172a;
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

.badge-category {
    background: #dcfce7;
    color: #14532d;
    border: 1px solid #4ade80;
    padding: 6px 12px;
    border-radius: 8px;
    font-size: 0.92rem;
}

.badge-confidence {
    background: #e0f2fe;
    color: #0c4a6e;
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
    color: #0369a1;
    font-size: 1.05rem;
}

.rec-card {
    border-radius: 10px;
    padding: 14px 16px;
    border-left: 5px solid;
}

.rec-card p {
    margin: 6px 0 0 0;
    color: #334155;
    font-size: 0.94rem;
    line-height: 1.45;
}

.rec-title {
    display: flex;
    align-items: center;
    font-weight: 700;
    font-size: 1rem;
}

.rec-yellow {
    background-color: #fefce8;
    border-color: #eab308;
    color: #713f12;
}
"""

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
            <div class="app-header-subtitle">UI Preview and Classification Simulation Mode</div>
        </div>
        """
    )

    with gr.Row():

        with gr.Column():

            image_input = gr.Image(
                type="pil",
                label="Upload Waste Image"
            )

            submit_button = gr.Button(
                "Submit",
                variant="primary"
            )

        with gr.Column():

            prediction_output = gr.Label(
                num_top_classes=5,
                label="Classification Probabilities"
            )

            recommendation_output = gr.Markdown(
                label="Recycling Recommendation"
            )

    submit_button.click(
        fn=fake_prediction,
        inputs=image_input,
        outputs=[
            prediction_output,
            recommendation_output
        ]
    )


if __name__ == "__main__":
    demo.launch()