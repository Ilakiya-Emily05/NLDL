from fpdf import FPDF
import os
from datetime import datetime

def generate_pdf_report(predictions, confidence_scores):
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", "B", 16)
    pdf.cell(200, 10, "NeuroDrift-AI Cognitive Session Report", ln=True, align="C")

    pdf.ln(10)
    pdf.set_font("Arial", "", 12)

    pdf.cell(200, 10, f"Generated On: {datetime.now()}", ln=True)

    pdf.ln(5)
    pdf.cell(200, 10, f"Total Prediction Windows: {len(predictions)}", ln=True)

    severe_count = predictions.count("Severe Cognitive Drift")
    mild_count = predictions.count("Mild Cognitive Drift")
    stable_count = predictions.count("Stable Cognitive State")

    pdf.cell(200, 10, f"Stable Windows: {stable_count}", ln=True)
    pdf.cell(200, 10, f"Mild Drift Windows: {mild_count}", ln=True)
    pdf.cell(200, 10, f"Severe Drift Windows: {severe_count}", ln=True)

    pdf.ln(8)

    avg_conf = round(sum(confidence_scores)/len(confidence_scores), 3)
    pdf.cell(200, 10, f"Average Prediction Confidence: {avg_conf}", ln=True)

    if severe_count > mild_count:
        recommendation = "High cognitive decline detected. Immediate break recommended."
    elif mild_count > stable_count:
        recommendation = "Mild fatigue observed. Attention recovery advised."
    else:
        recommendation = "User performance remained largely stable."

    pdf.ln(10)
    pdf.multi_cell(0, 10, f"System Recommendation: {recommendation}")

    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "outputs", "reports")
    os.makedirs(output_dir, exist_ok=True)

    file_path = os.path.join(output_dir, "NeuroDrift_Report.pdf")
    pdf.output(file_path)

    return file_path