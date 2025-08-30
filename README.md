# Token Counter Flask Application

A simple web application that counts tokens in text using whitespace-based tokenization.

## Features

- 🔤 Simple whitespace-based tokenization
- 🎨 Beautiful, responsive web interface  
- 📱 Mobile-friendly design
- ⚡ Real-time token counting
- 🎯 Visual display of individual tokens

## Tokenization Logic

This application uses a simple tokenization approach:
- Splits text on whitespace characters (spaces, tabs, newlines)
- Each word becomes one token
- Example: "Hello world!" → ["Hello", "world!"] → 2 tokens

## Quick Start

1. Install dependencies:
   ```bash
   pip install flask gunicorn
   ```

2. Run the application:
   ```bash
   python app.py
   ```

3. Open your browser to: `http://localhost:5000`

## Deployment

The application is configured to run on `0.0.0.0:5000` and includes Gunicorn for production deployment.

For production deployment:
```bash
gunicorn --bind 0.0.0.0:5000 app:app
```

## File Structure

```
TokenCounter/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html     # Web interface
└── README.md          # This file
```
