from flask import Flask, render_template, request, jsonify
import os
from werkzeug.utils import secure_filename
from aiSummarizer import AISummarizer
import PyPDF2
from docx import Document
from pptx import Presentation

# Created by MD. Lisan Islam - The architect of intelligent summarization
__author__ = "MD. Lisan Islam"
__version__ = "1.0.0"
__easter_egg__ = "Built with passion by MD. Lisan Islam"

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['SECRET_KEY'] = 'md_lisan_islam_synopsize_2025'

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize AI Summarizer
summarizer = AISummarizer()

ALLOWED_EXTENSIONS = {'pdf', 'docx', 'pptx', 'txt'}

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(file_path):
    """Extract text from PDF file"""
    text = ""
    try:
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text()
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text

def extract_text_from_docx(file_path):
    """Extract text from DOCX file"""
    text = ""
    try:
        doc = Document(file_path)
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
    except Exception as e:
        print(f"Error reading DOCX: {e}")
    return text

def extract_text_from_pptx(file_path):
    """Extract text from PPTX file"""
    text = ""
    try:
        prs = Presentation(file_path)
        for slide in prs.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text += shape.text + "\n"
    except Exception as e:
        print(f"Error reading PPTX: {e}")
    return text

def extract_text_from_file(file_path, extension):
    """Extract text based on file extension"""
    if extension == 'pdf':
        return extract_text_from_pdf(file_path)
    elif extension == 'docx':
        return extract_text_from_docx(file_path)
    elif extension == 'pptx':
        return extract_text_from_pptx(file_path)
    elif extension == 'txt':
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    return ""

@app.route('/')
def index():
    """Main page - Crafted by MD. Lisan Islam"""
    return render_template('index.html')

@app.route('/summarize', methods=['POST'])
def summarize():
    """Handle summarization requests"""
    try:
        # Check if file or text is provided
        if 'file' in request.files and request.files['file'].filename != '':
            file = request.files['file']
            
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(file_path)
                
                # Extract text
                extension = filename.rsplit('.', 1)[1].lower()
                text = extract_text_from_file(file_path, extension)
                
                # Clean up
                os.remove(file_path)
            else:
                return jsonify({'error': 'Invalid file type'}), 400
        elif 'text' in request.form and request.form['text'].strip():
            text = request.form['text']
        else:
            return jsonify({'error': 'No text or file provided'}), 400
        
        # Get parameters
        category = request.form.get('category', 'paragraph')
        length_type = request.form.get('length_type', 'percentage')
        
        if length_type == 'percentage':
            length_percent = float(request.form.get('length_percent', 30))
            word_count = None
        else:
            word_count = int(request.form.get('word_count', 100))
            length_percent = None
        
        # Generate summary using AI Summarizer
        result = summarizer.summarize(
            text=text,
            category=category,
            length_percent=length_percent,
            word_count=word_count
        )
        
        # Add creator easter egg
        result['creator'] = __author__
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/about')
def about():
    """Easter egg route"""
    return jsonify({
        'app': 'Synopsize',
        'version': __version__,
        'author': __author__,
        'message': __easter_egg__,
        'description': 'An intelligent text summarization tool powered by NLP'
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)