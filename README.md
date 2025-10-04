# 🧠 Synopsize - AI Text Summarizer
![Synopsize UI](readmeAssets/Synopsize.png)

An intelligent text summarization web application powered by Flask and NLTK.

**Created by:** MD. Lisan Islam  
**Version:** 1.0.0

## ✨ Features

- 📄 **Multi-format Support**: Upload PDF, DOCX, PPTX, or TXT files
- 🎯 **Category-based Summarization**: Optimized for different content types (Research Papers, News, Technical Docs, etc.)
- 📊 **Flexible Length Control**: Choose percentage-based or word-count-based summaries
- 🌓 **Dark/Light Mode**: Comfortable reading in any environment
- 📈 **Statistics Dashboard**: View original length, summary length, and compression ratio
- 🎨 **Modern UI**: Beautiful, responsive design with smooth animations
- 🥚 **Easter Eggs**: Hidden surprises for curious users!

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download
Download all the files and organize them in this structure:
```
synopsize/
│
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app.py
```

The application will start on `http://localhost:5000`

### Step 5: Open in Browser
Navigate to `http://localhost:5000` in your web browser.

## 📖 Usage

1. **Upload a File** or **Paste Text**
   - Click the upload area or drag & drop PDF, DOCX, PPTX, or TXT files
   - Alternatively, paste or type text directly in the text box

2. **Select Content Type**
   - Choose the category that best matches your content
   - Options: General Paragraph, Research Paper, News Article, Technical Document, Story, Business Document

3. **Set Summary Length**
   - **Percentage Mode**: Use slider to select 10-100% of original length
   - **Word Count Mode**: Enter specific number of words (10-10,000)

4. **Generate Summary**
   - Click "Summarize" button
   - View results with statistics
   - Copy summary to clipboard

5. **Toggle Theme**
   - Click the moon/sun icon in top-right corner to switch between dark and light modes

## 🎯 Content Type Optimization

- **Research Paper**: Prioritizes methodology, results, and conclusions
- **News Article**: Focuses on key facts and early paragraphs (inverted pyramid)
- **Technical Document**: Preserves technical terms and accuracy
- **Story/Narrative**: Maintains narrative flow
- **Business Document**: Highlights key decisions and outcomes
- **General Paragraph**: Balanced extractive summarization

## 🥚 Easter Eggs

Try to find the hidden easter eggs! Hints:
- Click on the footer author text
- Check the browser console
- Try the Konami code (↑↑↓↓←→←→BA)
- Visit `/about` endpoint

## 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **NLP**: NLTK (Natural Language Toolkit)
- **File Processing**: PyPDF2, python-docx, python-pptx
- **Frontend**: HTML5, CSS3, JavaScript
- **Icons**: Font Awesome 6

## 📝 API Endpoints

### `GET /`
Returns the main application page

### `POST /summarize`
Summarizes text or uploaded file

**Parameters:**
- `file` (optional): File upload
- `text` (optional): Text string
- `category`: Content type
- `length_type`: 'percentage' or 'words'
- `length_percent`: Percentage value (if percentage mode)
- `word_count`: Word count (if word mode)

**Response:**
```json
{
  "summary": "Summarized text...",
  "original_length": 500,
  "summary_length": 150,
  "compression_ratio": 30.0,
  "creator": "MD. Lisan Islam"
}
```

### `GET /about`
Returns application metadata (easter egg)

## 🐛 Troubleshooting

### NLTK Data Error
If you get NLTK data errors, run:
```python
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

### Port Already in Use
Change the port in `app.py`:
```python
app.run(debug=True, port=5001)  # Use different port
```

### File Upload Errors
- Ensure files are under 16MB
- Check file format is supported (PDF, DOCX, PPTX, TXT)
- Verify file is not corrupted

## 📄 License

Created by MD. Lisan Islam © 2025

## 🤝 Contributing

This project was created as a demonstration. Feel free to fork and modify for your needs!

## 📧 Contact

For questions or feedback, feel free to reach out!

---

**Built with ❤️ by MD. Lisan Islam**

🌟 Don't forget to check out the easter eggs! 🌟