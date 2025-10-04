"""
AI Text Summarizer Module
Author: MD. Lisan Islam
Version: 1.0.0
Description: Advanced NLP-based text summarization using extractive techniques
"""

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.probability import FreqDist
import re

class AISummarizer:
    """
    AI-powered text summarization engine
    Developer: MD. Lisan Islam
    """
    
    def __init__(self):
        """Initialize the summarizer with required NLTK data"""
        self._download_nltk_data()
        self.stop_words = set(stopwords.words('english'))
        
    def _download_nltk_data(self):
        """Download required NLTK datasets"""
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt')
        
        try:
            nltk.data.find('corpora/stopwords')
        except LookupError:
            nltk.download('stopwords')
    
    def preprocess_text(self, text, category):
        """
        Preprocess text based on content category
        
        Args:
            text (str): Input text to preprocess
            category (str): Content category for specialized preprocessing
            
        Returns:
            str: Preprocessed text
        """
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Category-specific preprocessing
        if category == 'research_paper':
            # Remove citation numbers like [1], [2], etc.
            text = re.sub(r'\[\d+\]', '', text)
            # Remove common academic formatting
            text = re.sub(r'et al\.?', 'et al', text)
        elif category == 'technical':
            # Preserve technical terms and code snippets
            # Remove common code comments
            text = re.sub(r'//.*?$', '', text, flags=re.MULTILINE)
            text = re.sub(r'/\*.*?\*/', '', text, flags=re.DOTALL)
        elif category == 'news':
            # Remove common news artifacts
            text = re.sub(r'\(Reuters\)|\(AP\)|\(AFP\)', '', text)
        elif category == 'business':
            # Preserve financial terms and metrics
            pass
        elif category == 'normal_study':
            # Remove common study artifacts, e.g., page numbers, references
            text = re.sub(r'Page \d+', '', text)
            text = re.sub(r'References:', '', text)
        elif category == 'project_documentation':
            # Remove section numbers, headers, and boilerplate
            text = re.sub(r'Section \d+(\.\d+)*', '', text)
            text = re.sub(r'Project Name:.*', '', text)
            text = re.sub(r'Author:.*', '', text)
            text = re.sub(r'Date:.*', '', text)
            # Remove common documentation headers
            text = re.sub(r'(Introduction|Overview|Summary|Conclusion|References):', '', text, flags=re.IGNORECASE)
        
        return text
    
    def calculate_sentence_scores(self, sentences, freq_dist, category):
        """
        Calculate importance scores for each sentence
        
        Args:
            sentences (list): List of sentences
            freq_dist (FreqDist): Word frequency distribution
            category (str): Content category for specialized scoring
            
        Returns:
            dict: Dictionary mapping sentence indices to scores
        """
        sentence_scores = {}
        
        for i, sentence in enumerate(sentences):
            sentence_words = word_tokenize(sentence.lower())
            sentence_words = [word for word in sentence_words if word.isalnum()]
            
            # Base score from word frequencies
            score = 0
            for word in sentence_words:
                if word in freq_dist:
                    score += freq_dist[word]
            
            # Normalize by sentence length to avoid bias toward longer sentences
            if len(sentence_words) > 0:
                sentence_scores[i] = score / len(sentence_words)
            else:
                sentence_scores[i] = 0
        
        # Apply category-specific scoring adjustments
        sentence_scores = self._apply_category_boost(
            sentences, sentence_scores, category
        )
        
        return sentence_scores
    
    def _apply_category_boost(self, sentences, sentence_scores, category):
        """
        Apply category-specific importance boosting

        Args:
            sentences (list): List of sentences
            sentence_scores (dict): Current sentence scores
            category (str): Content category

        Returns:
            dict: Updated sentence scores
        """
        if category == 'research_paper':
            keywords = [
                'result', 'conclusion', 'method', 'study', 'research',
                'significant', 'findings', 'demonstrate', 'evidence',
                'hypothesis', 'experiment', 'analysis', 'data'
            ]
            for i, sentence in enumerate(sentences):
                sentence_lower = sentence.lower()
                keyword_count = sum(1 for kw in keywords if kw in sentence_lower)
                if keyword_count > 0:
                    sentence_scores[i] *= (1 + 0.3 * keyword_count)
        elif category == 'news':
            for i in range(min(3, len(sentences))):
                sentence_scores[i] *= 1.4
            news_keywords = ['said', 'announced', 'reported', 'according']
            for i, sentence in enumerate(sentences):
                if any(kw in sentence.lower() for kw in news_keywords):
                    sentence_scores[i] *= 1.2
        elif category == 'technical':
            tech_keywords = [
                'algorithm', 'implementation', 'function', 'method',
                'system', 'process', 'architecture', 'design', 'performance'
            ]
            for i, sentence in enumerate(sentences):
                if any(kw in sentence.lower() for kw in tech_keywords):
                    sentence_scores[i] *= 1.3
        elif category == 'business':
            biz_keywords = [
                'revenue', 'profit', 'growth', 'market', 'customer',
                'strategy', 'increase', 'decrease', 'quarter', 'year'
            ]
            for i, sentence in enumerate(sentences):
                if any(kw in sentence.lower() for kw in biz_keywords):
                    sentence_scores[i] *= 1.3
        elif category == 'story':
            if len(sentences) > 0:
                sentence_scores[0] *= 1.3
                if len(sentences) > 1:
                    sentence_scores[-1] *= 1.2
        elif category == 'normal_study':
            study_keywords = [
                'study', 'student', 'course', 'lesson', 'topic', 'summary', 'important', 'key points', 'exam', 'review', 'note'
            ]
            for i, sentence in enumerate(sentences):
                if any(kw in sentence.lower() for kw in study_keywords):
                    sentence_scores[i] *= 1.25
            if len(sentences) > 0:
                sentence_scores[0] *= 1.15
                sentence_scores[len(sentences)-1] *= 1.1
        elif category == 'project_documentation':
            doc_keywords = [
                'requirement', 'design', 'implementation', 'testing', 'deployment', 'architecture', 'module', 'feature', 'objective', 'scope', 'result', 'summary', 'conclusion'
            ]
            for i, sentence in enumerate(sentences):
                if any(kw in sentence.lower() for kw in doc_keywords):
                    sentence_scores[i] *= 1.3
            for i, sentence in enumerate(sentences):
                if re.match(r'(Summary|Conclusion|Overview|Result)', sentence, re.IGNORECASE):
                    sentence_scores[i] *= 1.2
        return sentence_scores
    
    def calculate_target_sentences(self, sentences, text, length_percent, word_count):
        """
        Calculate the target number of sentences for the summary
        
        Args:
            sentences (list): List of sentences
            text (str): Full text
            length_percent (float): Desired percentage of original length
            word_count (int): Desired word count
            
        Returns:
            int: Target number of sentences
        """
        if word_count:
            # Estimate sentences needed for target word count
            total_words = len(word_tokenize(text))
            avg_words_per_sentence = total_words / len(sentences) if len(sentences) > 0 else 10
            num_sentences = max(1, int(word_count / avg_words_per_sentence))
        elif length_percent:
            num_sentences = max(1, int(len(sentences) * (length_percent / 100)))
        else:
            num_sentences = max(1, int(len(sentences) * 0.3))  # Default 30%
        
        # Ensure we don't exceed available sentences
        num_sentences = min(num_sentences, len(sentences))
        
        return num_sentences
    
    def summarize(self, text, category='paragraph', length_percent=None, word_count=None):
        """
        Generate an extractive summary of the input text
        
        Args:
            text (str): Input text to summarize
            category (str): Content category (paragraph, research_paper, news, etc.)
            length_percent (float): Desired summary length as percentage of original
            word_count (int): Desired summary length in words
            
        Returns:
            dict: Summary results including text, statistics, and metadata
        """
        # Validate input
        if not text or len(text.strip()) == 0:
            return {
                'summary': 'No text to summarize.',
                'original_length': 0,
                'summary_length': 0,
                'compression_ratio': 0
            }
        
        # Preprocess text
        text = self.preprocess_text(text, category)
        
        # Tokenize into sentences
        sentences = sent_tokenize(text)
        
        if len(sentences) == 0:
            return {
                'summary': 'Unable to process text.',
                'original_length': 0,
                'summary_length': 0,
                'compression_ratio': 0
            }
        
        # Calculate target number of sentences
        num_sentences = self.calculate_target_sentences(
            sentences, text, length_percent, word_count
        )
        
        # Tokenize words and remove stopwords
        words = word_tokenize(text.lower())
        words = [word for word in words if word.isalnum() and word not in self.stop_words]
        
        # Calculate word frequency distribution
        freq_dist = FreqDist(words)
        
        # Score sentences based on importance
        sentence_scores = self.calculate_sentence_scores(sentences, freq_dist, category)
        
        # Select top-ranked sentences
        top_sentences = sorted(
            sentence_scores, 
            key=sentence_scores.get, 
            reverse=True
        )[:num_sentences]
        
        # Sort selected sentences by original order to maintain coherence
        top_sentences.sort()
        
        # Build summary
        summary = ' '.join([sentences[i] for i in top_sentences])
        
        # Calculate statistics
        original_words = len(word_tokenize(text))
        summary_words = len(word_tokenize(summary))
        compression_ratio = (summary_words / original_words * 100) if original_words > 0 else 0
        
        return {
            'summary': summary,
            'original_length': original_words,
            'summary_length': summary_words,
            'compression_ratio': round(compression_ratio, 2)
        }
    
    def get_keywords(self, text, top_n=10):
        """
        Extract top keywords from text
        
        Args:
            text (str): Input text
            top_n (int): Number of top keywords to return
            
        Returns:
            list: List of (word, frequency) tuples
        """
        words = word_tokenize(text.lower())
        words = [word for word in words if word.isalnum() and word not in self.stop_words]
        freq_dist = FreqDist(words)
        return freq_dist.most_common(top_n)
    
    def get_sentence_importance(self, text):
        """
        Get importance scores for all sentences
        
        Args:
            text (str): Input text
            
        Returns:
            list: List of (sentence, score) tuples
        """
        sentences = sent_tokenize(text)
        words = word_tokenize(text.lower())
        words = [word for word in words if word.isalnum() and word not in self.stop_words]
        freq_dist = FreqDist(words)
        
        sentence_scores = self.calculate_sentence_scores(sentences, freq_dist, 'paragraph')
        
        return [(sentences[i], score) for i, score in sentence_scores.items()]