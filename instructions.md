## Overview

The purpose of this program is to create a text summarizer that uses .txt files.

## Core Functions

1. File Upload:
- For uploading .txt files, there will be the option of drag and drop
- As an additional feature, the option to browse the computers directory will be available.

2. Side by Side Viewing:
- Once the file is uploaded, the user will be able to view the original text document on the left, and the summarized text on the right. 

3. Modern UI
- The UI of this program will be clean and easy to read. 
- In addition, there will be a toggle to switch between light and dark mode. 

4. Additional Features
- The program will allow the user to download the summarized text to another text document.
- When the user is finished with the current document, the user will have the option to return to the homepage, allowing them to upload a new document if they so choose. 

## Technical Stack
Python (Flask)
HTML5
CSS
Groq API (API Key: See .env file - never commit API keys to version control)

## Project Structure

```
Capstone-Project-COP2501---Text-Summarizer/
│
├── app.py                          # Main Flask application file
├── requirements.txt                # Python dependencies
├── .env                            # Environment variables (API keys)
├── .gitignore                      # Git ignore file
├── README.md                       # Project documentation
├── instructions.md                 # Project instructions and specifications
│
├── templates/                      # HTML templates directory
│   ├── base.html                  # Base template with navigation and theme toggle
│   ├── index.html                 # Homepage with file upload interface
│   └── result.html                # Results page with side-by-side view
│
├── static/                         # Static files directory
│   ├── css/
│   │   ├── style.css              # Main stylesheet
│   │   └── theme.css              # Light/dark theme styles
│   └── js/
│       ├── main.js                # Main JavaScript for file handling
│       └── theme.js               # Theme toggle functionality
│
└── uploads/                        # Directory for uploaded files (created at runtime)
    └── .gitkeep                    # Keep directory in git
```

### File Descriptions:

- **app.py**: Contains Flask routes, file upload handling, Groq API integration, and text summarization logic
- **requirements.txt**: Lists all Python packages needed (Flask, python-dotenv, groq, etc.)
- **.env**: Stores sensitive information like API keys (not committed to git)
- **templates/**: Contains Jinja2 HTML templates for the web interface
- **static/**: Contains CSS and JavaScript files for styling and interactivity
- **uploads/**: Temporary storage for uploaded .txt files

## Setup Instructions

### Prerequisites

Before setting up the project, ensure you have the following installed:
- **Python 3.8 or higher** (check with `python --version` or `python3 --version`)
- **pip** (Python package installer, usually comes with Python)
- **Git** (optional, for cloning the repository)

### Step 1: Clone or Download the Repository

If using Git:
```bash
git clone <repository-url>
cd Capstone-Project-COP2501---Text-Summarizer
```

Or download and extract the project folder to your desired location.

### Step 2: Create a Virtual Environment (Recommended)

It's recommended to use a virtual environment to isolate project dependencies:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt when the virtual environment is active.

### Step 3: Install Dependencies

Install all required Python packages:

```bash
pip install -r requirements.txt
```

If `requirements.txt` doesn't exist yet, install the packages manually:
```bash
pip install flask python-dotenv groq
```

### Step 4: Set Up Environment Variables

1. Create a `.env` file in the root directory of the project
2. Add your Groq API key to the file:
```
GROQ_API_KEY=your_api_key_here
```

3. (Optional) You can also specify a Groq model to use. If not specified, the app will use `llama-3.1-8b-instant` and automatically try alternatives if needed:
```
GROQ_MODEL=llama-3.1-8b-instant
```

**Available models:** `llama-3.1-8b-instant`, `llama-3.3-70b-versatile`, `mixtral-8x7b-32768`

**Important:** The `.env` file should be added to `.gitignore` to keep your API key secure.

### Step 5: Create Required Directories

Create the `uploads` directory if it doesn't exist:
```bash
mkdir uploads
```

Or the application will create it automatically on first run.

### Step 6: Run the Application

Start the Flask development server:

```bash
python app.py
```

Or if using Python 3 explicitly:
```bash
python3 app.py
```

You should see output indicating the server is running, typically:
```
 * Running on http://127.0.0.1:5000
```

### Step 7: Access the Application

Open your web browser and navigate to:
```
http://localhost:5000
```
or
```
http://127.0.0.1:5000
```

### Troubleshooting

**Issue: Module not found errors**
- Ensure your virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

**Issue: Port already in use**
- Change the port in `app.py` or stop the process using port 5000

**Issue: API errors**
- Verify your Groq API key is correct in the `.env` file
- Check your internet connection
- Ensure you have API credits/quota available

**Issue: File upload not working**
- Ensure the `uploads` directory exists and has write permissions
- Check that you're uploading `.txt` files only

### Development Notes

- The application runs in debug mode by default for development
- Uploaded files are stored temporarily in the `uploads/` directory
- Remember to deactivate your virtual environment when done: `deactivate`
