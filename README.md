# Simple Translator

A language translation API built with **Python, LangChain, FastAPI and LangServe**. It uses an OpenAI language model to translate user-provided text into a specified language.

## Project Setup

### 1. Clone or open the project

Open the project folder in VS Code and launch the integrated terminal.

### 2. Create a virtual environment

```bash
python -m venv translator
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\translator\Scripts\Activate.ps1
```

**Windows CMD:**

```cmd
translator\Scripts\activate
```

### 4. Upgrade pip

```bash
python -m pip install --upgrade pip
```

### 5. Install project dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root directory:

```env
OPENAI_API_KEY=your_openai_api_key
```

Replace the placeholder with your actual OpenAI API key.

**Important:** Never upload your `.env` file or expose your API key publicly.

## Running the Application

Start the FastAPI server:

```bash
python demo.py
```

The application runs locally on port `8000`.

## API Documentation and Testing

Once the server is running, access:

- **Swagger UI:** http://localhost:8000/docs
- **LangServe Playground:** http://localhost:8000/chain/playground/

Use the interactive interface to provide the target language and text to translate.

## Deactivating the Virtual Environment

When you're finished working:

```bash
deactivate
```

## Technologies Used

- Python
- LangChain
- OpenAI
- FastAPI
- LangServe
- Uvicorn
- Python-dotenv
