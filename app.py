"""
Token Counter Flask Application

This is a simple web application that counts tokens in text.
Tokenization is done by splitting text on whitespace characters.
"""

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def tokenize_text(text):
    """
    Simple tokenizer that splits text based on whitespace.
    
    Args:
        text (str): Input text to tokenize
        
    Returns:
        tuple: (tokens_list, token_count)
    """
    if not text or not text.strip():
        return [], 0
    
    # Split text by whitespace (spaces, tabs, newlines)
    tokens = text.split()
    return tokens, len(tokens)

@app.route('/')
def index():
    """Main page with the tokenizer interface"""
    return render_template('index.html')

@app.route('/tokenize', methods=['POST'])
def tokenize():
    """API endpoint to tokenize text"""
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        tokens, count = tokenize_text(text)
        
        return jsonify({
            'success': True,
            'text': text,
            'tokens': tokens,
            'token_count': count
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

if __name__ == '__main__':
    # Run in debug mode for development
    app.run(debug=True, host='0.0.0.0', port=5000)
