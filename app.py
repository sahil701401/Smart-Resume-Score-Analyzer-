"""
Smart Resume Score Analyzer

A Flask web application that analyzes resume-job match using NLP techniques.
"""

from flask import Flask, render_template, request, flash, redirect, url_for
import os
from werkzeug.utils import secure_filename

# Import custom modules
from modules.resume_parser import extract_text_from_file
from modules.text_cleaner import preprocess_text
from modules.skill_extractor import extract_skills
from modules.similarity_calculator import calculate_similarity, calculate_section_similarity
from modules.scorer import calculate_overall_score
from modules.suggestion_generator import generate_suggestions

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'  # Change this in production
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Allowed file extensions
ALLOWED_EXTENSIONS = {'pdf', 'docx'}

def allowed_file(filename):
    """Check if the file has an allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def index():
    """Home page with upload form."""
    if request.method == 'POST':
        # Check if files are present
        if 'resume' not in request.files or 'job_description' not in request.files:
            flash('Both resume and job description files are required.')
            return redirect(request.url)

        resume_file = request.files['resume']
        job_desc_file = request.files['job_description']

        if resume_file.filename == '' or job_desc_file.filename == '':
            flash('Both files must be selected.')
            return redirect(request.url)

        if not (allowed_file(resume_file.filename) and allowed_file(job_desc_file.filename)):
            flash('Only PDF and DOCX files are allowed.')
            return redirect(request.url)

        # Save uploaded files
        resume_filename = secure_filename(resume_file.filename)
        job_desc_filename = secure_filename(job_desc_file.filename)

        resume_path = os.path.join(app.config['UPLOAD_FOLDER'], resume_filename)
        job_desc_path = os.path.join(app.config['UPLOAD_FOLDER'], job_desc_filename)

        resume_file.save(resume_path)
        job_desc_file.save(job_desc_path)

        # Process files and calculate scores
        try:
            resume_text = extract_text_from_file(resume_path)
            job_desc_text = extract_text_from_file(job_desc_path)

            # Preprocess texts
            processed_resume = preprocess_text(resume_text)
            processed_job_desc = preprocess_text(job_desc_text)

            # Extract skills
            resume_skills = extract_skills(processed_resume)
            job_skills = extract_skills(processed_job_desc)

            matched_skills = list(set(resume_skills) & set(job_skills))
            missing_skills = list(set(job_skills) - set(resume_skills))

            # Calculate similarities
            overall_similarity = calculate_similarity(processed_resume, processed_job_desc)

            # For section-wise scores, we'll use a simple approach (can be improved)
            resume_sections = {
                'experience': processed_resume,  # Placeholder - in real app, parse sections
                'skills': ' '.join(resume_skills),
                'education': processed_resume  # Placeholder
            }
            section_scores = calculate_section_similarity(resume_sections, processed_job_desc)

            # Calculate overall score
            overall_score = calculate_overall_score(overall_similarity, matched_skills, missing_skills)

            # Generate suggestions
            suggestions = generate_suggestions(matched_skills, missing_skills, overall_score, section_scores)

            # Clean up uploaded files
            os.remove(resume_path)
            os.remove(job_desc_path)

            return render_template('results.html',
                                 overall_score=overall_score,
                                 matched_skills=matched_skills,
                                 missing_skills=missing_skills,
                                 section_scores=section_scores,
                                 suggestions=suggestions)

        except Exception as e:
            flash(f'An error occurred while processing the files: {str(e)}')
            # Clean up files in case of error
            if os.path.exists(resume_path):
                os.remove(resume_path)
            if os.path.exists(job_desc_path):
                os.remove(job_desc_path)
            return redirect(request.url)

    return render_template('index.html')

if __name__ == '__main__':
    # Create uploads directory if it doesn't exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.run(debug=True)
