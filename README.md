# Simple Translator API 🌍

An AI-powered language translation application built with **Python, LangChain, OpenAI, FastAPI and LangServe**.

Simple Translator demonstrates how Large Language Models (LLMs) can be integrated into practical applications using the LangChain ecosystem. It provides a translation chain exposed through an API, alongside an interactive playground for testing translation requests.

## 📸 Application Preview

### Translation Input

The LangServe Playground allows users to provide text and specify their desired target language.

![Translation Input](screenshots/playground-input-french.png)

### Translation Output

The application processes the input using an OpenAI/GoogleAI language model and returns the translated text.

![Translation Output](screenshots/playground-output-french.png)

## 🚀 Features

- AI-powered text translation.
- Target language selection.
- Integration with OpenAI language models.
- LangChain-powered translation pipeline.
- REST API exposure using FastAPI and LangServe.
- Interactive API testing through the LangServe Playground.
- Secure API credential management using environment variables.

## 🛠️ Technologies & Tools

| Technology    | Description                                 |
| ------------- | ------------------------------------------- |
| Python        | Core programming language                   |
| LangChain     | Building the LLM-powered translation chain  |
| OpenAI API    | AI model integration                        |
| GPT-4o mini   | Language model used for translation         |
| FastAPI       | API framework                               |
| LangServe     | Deploying LangChain chains as API endpoints |
| Uvicorn       | ASGI server                                 |
| Python-dotenv | Environment variable management             |
| Git & GitHub  | Version control and repository hosting      |

## 📂 Project Structure

```text
simple-translator/
│
├── screenshots/
│   ├── playground-input-french.png
│   └── playground-output-french.png
│
├── .gitignore
├── demo.py
├── README.md
└── requirements.txt
```

**Note:** The `.env` file and `translator/` virtual environment are intentionally excluded from version control.

## ⚙️ Getting Started

Follow the instructions below to set up and run the application on your local machine.

### Prerequisites

- Python installed on your machine.
- Git installed on your machine.
- An OpenAI API account.
- An OpenAI API key with available credits.

### 1. Clone the Repository

```bash
git clone https://github.com/elnurrain7/langServe-translation-app.git
```

### 2. Navigate to the Project Directory

```bash
cd langServe-translation-app
```

### 3. Create a Virtual Environment

```bash
python -m venv translator
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\translator\Scripts\Activate.ps1
```

For Windows Command Prompt:

```cmd
translator\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the root directory of the project.

Add your OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key
```

Replace the placeholder with your actual API key.

**Security:** Never expose your API key or commit your `.env` file to a public repository.

### 7. Run the Application

Start the application using:

```bash
python demo.py
```

### 8. Access the Interactive Playground

Once the server has started, open your browser and navigate to:

```text
http://localhost:8000/chain/playground/
```

You can now submit translation requests and view the generated responses.

## 🔄 How It Works

The application follows a straightforward processing workflow:

1. The user provides the text to be translated.
2. The user specifies the target language.
3. The input is passed to the LangChain translation chain.
4. The chain communicates with the OpenAI language model.
5. The model generates the translated response.
6. The result is returned through the API and displayed in the LangServe Playground.

## 🔌 API Endpoints

The application exposes its LangChain functionality through LangServe.

| Endpoint             | Purpose                                   |
| -------------------- | ----------------------------------------- |
| `/chain/invoke`      | Invokes the translation chain             |
| `/chain/playground/` | Provides an interactive testing interface |

**Base URL:** `http://localhost:8000`

## 🔐 Environment Configuration

The application uses environment variables to manage sensitive credentials.

| Variable         | Description                                     |
| ---------------- | ----------------------------------------------- |
| `OPENAI_API_KEY` | API key used to authenticate requests to OpenAI |

Ensure that your API key is configured correctly before starting the application.

## 💡 Key Learning Outcomes

Building this project provided practical experience with:

- Python virtual environments and dependency management.
- Environment variables and secure API credential management.
- Integrating OpenAI models with LangChain.
- Building LLM-powered processing chains.
- Exposing AI applications through FastAPI and LangServe.
- Running API applications with Uvicorn.
- Testing API endpoints through an interactive playground.
- Version control and project management using Git and GitHub.

## 🔮 Future Improvements

Potential improvements for future versions include:

- Developing a dedicated frontend interface.
- Supporting additional translation features.
- Implementing translation history.
- Improving error handling and input validation.
- Integrating additional LLM providers.
- Deploying the application to a cloud environment.

## 👨‍💻 Author

**Muhammad Nurrain**

Aspiring AI and Software Developer passionate about Python, Artificial Intelligence, Large Language Models and building practical technology solutions.

- **GitHub:** [elnurrain7](https://github.com/elnurrain7)
- **Project Repository:** [Simple Translator API](https://github.com/elnurrain7/langServe-translation-app)

---

_Developed as a hands-on project to explore the LangChain ecosystem and the development of AI-powered applications._
