# Smart Resume Score Analyzer

A web application that analyzes resume-job match using Natural Language Processing (NLP) techniques. Upload your resume and a job description to get a detailed analysis including match scores, matched/missing skills, section-wise scores, and improvement suggestions.

## Features

- **Resume Parsing**: Extracts text from PDF and DOCX files
- **Text Processing**: Cleans and preprocesses text using NLTK
- **Skill Extraction**: Identifies skills using spaCy NLP
- **Similarity Calculation**: Computes TF-IDF and cosine similarity
- **Scoring System**: Provides overall and section-wise match scores
- **Improvement Suggestions**: Generates personalized resume improvement tips
- **Web Interface**: Clean, responsive Flask web application

## Technologies Used

- **Backend**: Python, Flask
- **NLP**: spaCy, NLTK
- **Machine Learning**: scikit-learn (TF-IDF, Cosine Similarity)
- **File Processing**: PyPDF2, python-docx
- **Frontend**: HTML, CSS

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/smart-resume-analyzer.git
   cd smart-resume-analyzer
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Download spaCy language model:
   ```bash
   python -m spacy download en_core_web_sm
   ```

## Usage

1. Run the application:
   ```bash
   python app.py
   ```

2. Open your browser and go to `http://localhost:5000`

3. Upload your resume (PDF or DOCX) and a job description file

4. Click "Analyze Resume" to get detailed analysis results

## Project Structure

```
smart-resume-analyzer/
├── app.py                      # Main Flask application
├── index.html                  # Client-side version (no server required)
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── modules/
│   ├── resume_parser.py        # Resume text extraction
│   ├── text_cleaner.py         # Text preprocessing
│   ├── skill_extractor.py      # Skill identification
│   ├── similarity_calculator.py # TF-IDF and cosine similarity
│   ├── scorer.py               # Score calculation
│   └── suggestion_generator.py # Improvement suggestions
├── templates/
│   ├── index.html              # Flask upload form
│   └── results.html            # Flask analysis results
├── static/
│   └── styles.css              # CSS styles
└── uploads/                    # Temporary file storage (created automatically)
```

## How It Works

1. **Text Extraction**: Extracts text from uploaded PDF/DOCX files
2. **Preprocessing**: Cleans text, removes stopwords, performs lemmatization
3. **Skill Extraction**: Uses spaCy to identify potential skills
4. **Similarity Analysis**: Calculates TF-IDF vectors and cosine similarity
5. **Scoring**: Computes overall match score and section-wise scores
6. **Suggestions**: Generates improvement recommendations based on analysis

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

Built as a portfolio project demonstrating NLP and web development skills.
