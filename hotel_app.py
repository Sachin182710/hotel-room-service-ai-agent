from flask import Flask, request, send_file, jsonify
from docx import Document
import os
from datetime import datetime

app = Flask(__name__)

# Folder for storing resumes
OUTPUT_FOLDER = "generated_resumes"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def build_resume(data):
    """Create a resume using python-docx"""
    doc = Document()

    # Header
    doc.add_heading(data['full_name'], level=0)
    doc.add_paragraph(f"Email: {data['email']} | Phone: {data['phone']}")

    # Summary
    doc.add_heading("Professional Summary", level=1)
    doc.add_paragraph(data['summary'])

    # Skills
    doc.add_heading("Skills", level=1)
    skill_list = data['skills'].split(",")
    for skill in skill_list:
        doc.add_paragraph(f"• {skill.strip()}")

    # Experience
    doc.add_heading("Experience", level=1)
    doc.add_paragraph(f"{data['job_title']} — {data['company']}")
    doc.add_paragraph(f"{data['exp_details']}")

    # Education
    doc.add_heading("Education", level=1)
    doc.add_paragraph(f"{data['education']}")

    # Certifications
    doc.add_heading("Certifications", level=1)
    doc.add_paragraph(data['certifications'])

    # Projects
    doc.add_heading("Projects", level=1)
    doc.add_paragraph(data['projects'])

    # Save file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"resume_{timestamp}.docx"
    filepath = os.path.join(OUTPUT_FOLDER, filename)
    doc.save(filepath)

    return filepath


@app.route('/generate_resume', methods=['POST'])
def generate_resume():
    try:
        data = request.json

        # Validate
        required_fields = ["full_name", "email", "phone", "summary",
                           "skills", "job_title", "company", "exp_details",
                           "education", "certifications", "projects"]

        for f in required_fields:
            if f not in data or data[f].strip() == "":
                return jsonify({"error": f"{f} is missing"}), 400

        # Build resume
        resume_path = build_resume(data)

        return send_file(resume_path, as_attachment=True)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/')
def home():
    return "Resume Builder Backend is Running!"


if __name__ == '__main__':
    app.run(debug=True)