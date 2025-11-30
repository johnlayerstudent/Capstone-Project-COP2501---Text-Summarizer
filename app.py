from flask import Flask, render_template, request, redirect, url_for, send_file, flash
from werkzeug.utils import secure_filename
import os
from dotenv import load_dotenv
from groq import Groq
import uuid

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.urandom(24)  # For flash messages
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'txt'}

# Ensure uploads directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize Groq client
groq_api_key = os.getenv('GROQ_API_KEY')
if not groq_api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables. Please check your .env file.")

client = Groq(api_key=groq_api_key)

# Get model from environment variable or use default
GROQ_MODEL = os.getenv('GROQ_MODEL', 'llama-3.1-8b-instant')


def allowed_file(filename):
    """Check if file has allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


def summarize_text(text):
    """Summarize text using Groq API"""
    # List of models to try (in order of preference)
    models = [
        GROQ_MODEL,  # User-specified or default model
        "llama-3.1-8b-instant",     # Fast 8B model (commonly available)
        "llama-3.3-70b-versatile", # Latest 70B model
        "mixtral-8x7b-32768"        # Alternative model
    ]
    
    # Remove duplicates while preserving order
    seen = set()
    unique_models = []
    for model in models:
        if model not in seen:
            seen.add(model)
            unique_models.append(model)
    
    last_error = None
    for model in unique_models:
        try:
            chat_completion = client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful assistant that creates concise and accurate summaries of text documents. Provide clear, well-structured summaries that capture the main points and key information."
                    },
                    {
                        "role": "user",
                        "content": f"Please summarize the following text:\n\n{text}"
                    }
                ],
                model=model,
                temperature=0.7,
                max_tokens=2000
            )
            return chat_completion.choices[0].message.content
        except Exception as e:
            last_error = e
            error_str = str(e).lower()
            # If model is decommissioned or unavailable, try next model
            if "model_decommissioned" in error_str or "model_not_found" in error_str or "invalid model" in error_str:
                continue
            else:
                # For other errors, raise immediately
                raise Exception(f"Error summarizing text: {str(e)}")
    
    # If all models failed, raise the last error
    raise Exception(f"Error summarizing text: All models unavailable. Last error: {str(last_error)}")


@app.route('/')
def index():
    """Homepage with file upload"""
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and summarization"""
    if 'file' not in request.files:
        flash('No file selected', 'error')
        return redirect(url_for('index'))
    
    file = request.files['file']
    
    if file.filename == '':
        flash('No file selected', 'error')
        return redirect(url_for('index'))
    
    if file and allowed_file(file.filename):
        try:
            # Read file content
            text_content = file.read().decode('utf-8')
            
            if not text_content.strip():
                flash('The file is empty', 'error')
                return redirect(url_for('index'))
            
            # Generate unique filename for storage
            unique_id = str(uuid.uuid4())
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], f"{unique_id}_{filename}")
            
            # Save original file
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(text_content)
            
            # Summarize text
            summarized_text = summarize_text(text_content)
            
            # Save summarized text
            summary_filepath = os.path.join(app.config['UPLOAD_FOLDER'], f"{unique_id}_summary.txt")
            with open(summary_filepath, 'w', encoding='utf-8') as f:
                f.write(summarized_text)
            
            # Pass data to result page (use just the filename for download, not full path)
            summary_filename = os.path.basename(summary_filepath)
            return render_template('result.html', 
                                 original_text=text_content,
                                 summarized_text=summarized_text,
                                 filename=filename,
                                 summary_filename=summary_filename)
        
        except UnicodeDecodeError:
            flash('Error reading file. Please ensure it is a valid text file.', 'error')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f'Error processing file: {str(e)}', 'error')
            return redirect(url_for('index'))
    else:
        flash('Invalid file type. Please upload a .txt file.', 'error')
        return redirect(url_for('index'))


@app.route('/download/<path:filename>')
def download_file(filename):
    """Download the summarized text file"""
    try:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True, download_name='summary.txt')
        else:
            flash('File not found', 'error')
            return redirect(url_for('index'))
    except Exception as e:
        flash(f'Error downloading file: {str(e)}', 'error')
        return redirect(url_for('index'))


if __name__ == '__main__':
    import socket
    
    # Function to find an available port
    def find_free_port(start_port=5000, max_attempts=10):
        for port in range(start_port, start_port + max_attempts):
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.bind(('127.0.0.1', port))
                    return port
            except OSError:
                continue
        raise RuntimeError("Could not find an available port")
    
    # Get port from environment variable or use default
    port = int(os.getenv('FLASK_PORT', 5000))
    
    # Try to use the specified port, or find a free one
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(('127.0.0.1', port))
    except OSError:
        print(f"Port {port} is not available. Searching for an alternative port...")
        port = find_free_port(5000)
        print(f"Using port {port} instead.")
    
    print(f"\n{'='*50}")
    print(f"Server starting on http://127.0.0.1:{port}")
    print(f"Open this URL in your browser to access the application")
    print(f"{'='*50}\n")
    
    app.run(debug=True, host='127.0.0.1', port=port)

