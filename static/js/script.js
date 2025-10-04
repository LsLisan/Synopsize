/**
 * Synopsize - AI Text Summarizer
 * JavaScript Controller
 * Created by: MD. Lisan Islam
 * Version: 1.0.0
 */

// Easter Egg Metadata
const CREATOR = "MD. Lisan Islam";
const APP_VERSION = "1.0.0";
const SECRET_MESSAGE = "This amazing app was crafted by MD. Lisan Islam with ❤️";

// DOM Elements
const themeToggle = document.getElementById('themeToggle');
const themeIcon = document.getElementById('themeIcon');
const uploadArea = document.getElementById('uploadArea');
const uploadBtn = document.getElementById('uploadBtn');
const fileInput = document.getElementById('fileInput');
const textInput = document.getElementById('textInput');
const fileInfo = document.getElementById('fileInfo');
const fileName = document.getElementById('fileName');
const removeFile = document.getElementById('removeFile');
const categorySelect = document.getElementById('categorySelect');
const lengthTabs = document.querySelectorAll('.length-tab');
const percentageInput = document.getElementById('percentageInput');
const wordCountInput = document.getElementById('wordCountInput');
const lengthSlider = document.getElementById('lengthSlider');
const sliderValue = document.getElementById('sliderValue');
const wordCount = document.getElementById('wordCount');
const summarizeBtn = document.getElementById('summarizeBtn');
const loading = document.getElementById('loading');
const resultsSection = document.getElementById('resultsSection');
const errorMessage = document.getElementById('errorMessage');
const errorText = document.getElementById('errorText');
const summaryText = document.getElementById('summaryText');
const originalLength = document.getElementById('originalLength');
const summaryLength = document.getElementById('summaryLength');
const compressionRatio = document.getElementById('compressionRatio');
const copyBtn = document.getElementById('copyBtn');

// State
let selectedFile = null;
let currentTheme = localStorage.getItem('theme') || 'light';
let lengthType = 'percentage';

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    initializeTheme();
    initializeEventListeners();
    console.log(`%c${SECRET_MESSAGE}`, 'color: #6366f1; font-size: 16px; font-weight: bold;');
});

// Theme Functions
function initializeTheme() {
    document.body.setAttribute('data-theme', currentTheme);
    updateThemeIcon();
}

function toggleTheme() {
    currentTheme = currentTheme === 'light' ? 'dark' : 'light';
    document.body.setAttribute('data-theme', currentTheme);
    localStorage.setItem('theme', currentTheme);
    updateThemeIcon();
}

function updateThemeIcon() {
    if (currentTheme === 'dark') {
        themeIcon.classList.remove('fa-moon');
        themeIcon.classList.add('fa-sun');
    } else {
        themeIcon.classList.remove('fa-sun');
        themeIcon.classList.add('fa-moon');
    }
}

// Event Listeners
function initializeEventListeners() {
    // Theme toggle
    themeToggle.addEventListener('click', toggleTheme);

    // Upload area
    uploadArea.addEventListener('click', () => fileInput.click());
    uploadBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        fileInput.click();
    });

    // File input
    fileInput.addEventListener('change', handleFileSelect);

    // Drag and drop
    uploadArea.addEventListener('dragover', handleDragOver);
    uploadArea.addEventListener('dragleave', handleDragLeave);
    uploadArea.addEventListener('drop', handleDrop);

    // Remove file
    removeFile.addEventListener('click', clearFile);

    // Length type tabs
    lengthTabs.forEach(tab => {
        tab.addEventListener('click', () => switchLengthType(tab.dataset.type));
    });

    // Slider
    lengthSlider.addEventListener('input', updateSliderValue);

    // Summarize button
    summarizeBtn.addEventListener('click', handleSummarize);

    // Copy button
    copyBtn.addEventListener('click', copyToClipboard);
}

// File Handling
function handleFileSelect(e) {
    const file = e.target.files[0];
    if (file) {
        setFile(file);
    }
}

function handleDragOver(e) {
    e.preventDefault();
    uploadArea.classList.add('drag-over');
}

function handleDragLeave(e) {
    e.preventDefault();
    uploadArea.classList.remove('drag-over');
}

function handleDrop(e) {
    e.preventDefault();
    uploadArea.classList.remove('drag-over');

    const file = e.dataTransfer.files[0];
    if (file) {
        const validTypes = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'application/vnd.openxmlformats-officedocument.presentationml.presentation', 'text/plain'];

        if (validTypes.includes(file.type) || file.name.endsWith('.txt')) {
            fileInput.files = e.dataTransfer.files;
            setFile(file);
        } else {
            showError('Invalid file type. Please upload PDF, DOCX, PPTX, or TXT files.');
        }
    }
}

function setFile(file) {
    selectedFile = file;
    fileName.textContent = file.name;
    fileInfo.style.display = 'flex';
    uploadArea.style.display = 'none';
    textInput.value = '';
    hideError();
}

function clearFile() {
    selectedFile = null;
    fileInput.value = '';
    fileInfo.style.display = 'none';
    uploadArea.style.display = 'block';
}

// Length Type Switch
function switchLengthType(type) {
    lengthType = type;

    lengthTabs.forEach(tab => {
        if (tab.dataset.type === type) {
            tab.classList.add('active');
        } else {
            tab.classList.remove('active');
        }
    });

    if (type === 'percentage') {
        percentageInput.style.display = 'block';
        wordCountInput.style.display = 'none';
    } else {
        percentageInput.style.display = 'none';
        wordCountInput.style.display = 'block';
    }
}

function updateSliderValue() {
    sliderValue.textContent = lengthSlider.value;
}

// Summarization
async function handleSummarize() {
    // Validation
    if (!selectedFile && !textInput.value.trim()) {
        showError('Please provide text or upload a file to summarize.');
        return;
    }

    // Prepare form data
    const formData = new FormData();

    if (selectedFile) {
        formData.append('file', selectedFile);
    } else {
        formData.append('text', textInput.value);
    }

    formData.append('category', categorySelect.value);
    formData.append('length_type', lengthType);

    if (lengthType === 'percentage') {
        formData.append('length_percent', lengthSlider.value);
    } else {
        formData.append('word_count', wordCount.value);
    }

    // Show loading
    summarizeBtn.disabled = true;
    loading.style.display = 'block';
    resultsSection.style.display = 'none';
    hideError();

    try {
        const response = await fetch('/summarize', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (response.ok) {
            displayResults(data);
            // Console easter egg
            if (data.creator) {
                console.log(`%c✨ Created by: ${data.creator}`, 'color: #8b5cf6; font-size: 14px;');
            }
        } else {
            showError(data.error || 'An error occurred while summarizing.');
        }
    } catch (error) {
        showError('Network error. Please check your connection and try again.');
        console.error('Error:', error);
    } finally {
        summarizeBtn.disabled = false;
        loading.style.display = 'none';
    }
}

function displayResults(data) {
    summaryText.textContent = data.summary;
    originalLength.textContent = data.original_length.toLocaleString();
    summaryLength.textContent = data.summary_length.toLocaleString();
    compressionRatio.textContent = data.compression_ratio;

    resultsSection.style.display = 'block';
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Copy to Clipboard
async function copyToClipboard() {
    try {
        await navigator.clipboard.writeText(summaryText.textContent);

        const icon = copyBtn.querySelector('i');
        const text = copyBtn.childNodes[1];

        icon.classList.remove('fa-copy');
        icon.classList.add('fa-check');
        text.textContent = ' Copied!';
        copyBtn.classList.add('copied');

        setTimeout(() => {
            icon.classList.remove('fa-check');
            icon.classList.add('fa-copy');
            text.textContent = ' Copy';
            copyBtn.classList.remove('copied');
        }, 2000);
    } catch (error) {
        showError('Failed to copy to clipboard.');
    }
}

// Error Handling
function showError(message) {
    errorText.textContent = message;
    errorMessage.style.display = 'flex';

    setTimeout(() => {
        hideError();
    }, 5000);
}

function hideError() {
    errorMessage.style.display = 'none';
}

// Easter Egg Function
function revealEasterEgg() {
    const messages = [
        `🎉 Surprise! This app was created by ${CREATOR}`,
        `✨ Version ${APP_VERSION} - Crafted with love by ${CREATOR}`,
        `🚀 Built by ${CREATOR} - Master of AI Summarization`,
        `💡 ${CREATOR} spent countless hours perfecting this for you!`,
        `🌟 Special thanks to ${CREATOR} for making this awesome!`
    ];

    const randomMessage = messages[Math.floor(Math.random() * messages.length)];

    alert(randomMessage);

    // Console easter egg
    console.log('%c════════════════════════════════════════', 'color: #6366f1;');
    console.log('%c      SYNOPSIZE - EASTER EGG FOUND!     ', 'color: #8b5cf6; font-size: 16px; font-weight: bold;');
    console.log('%c════════════════════════════════════════', 'color: #6366f1;');
    console.log(`%c👨‍💻 Developer: ${CREATOR}`, 'color: #10b981; font-size: 14px;');
    console.log(`%c📦 Version: ${APP_VERSION}`, 'color: #10b981; font-size: 14px;');
    console.log(`%c💻 Technology: Flask + NLTK + AI`, 'color: #10b981; font-size: 14px;');
    console.log(`%c🎯 Purpose: Intelligent Text Summarization`, 'color: #10b981; font-size: 14px;');
    console.log('%c════════════════════════════════════════', 'color: #6366f1;');
    console.log(`%c${SECRET_MESSAGE}`, 'color: #ef4444; font-size: 14px; font-weight: bold;');
    console.log('%c════════════════════════════════════════', 'color: #6366f1;');
}

// Konami Code Easter Egg
let konamiCode = [];
const konamiSequence = ['ArrowUp', 'ArrowUp', 'ArrowDown', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'ArrowLeft', 'ArrowRight', 'b', 'a'];

document.addEventListener('keydown', (e) => {
    konamiCode.push(e.key);
    konamiCode = konamiCode.slice(-10);

    if (konamiCode.join(',') === konamiSequence.join(',')) {
        revealEasterEgg();
        konamiCode = [];
    }
});