# Chatbot LLM Model

**Project maintained by [pravin-python](https://github.com/pravin-python)**

---

## 📖 About

This repository contains a **Python-based Chatbot LLM (Large Language Model)** prototype. The project demonstrates how to build an intelligent chatbot using modern LLM technologies, making it easy to integrate with APIs, custom datasets, and existing language models. This chatbot is designed with scalability, modularity, and ease of deployment in mind.

### Key Features
- 🤖 LLM-powered conversational AI
- 🔄 Caching system for optimized response times
- 🗄️ Database integration for chat history persistence
- 🌐 RESTful API using FastAPI
- 📝 Multilingual support capabilities
- 🔧 Highly modular and customizable architecture

---

## 📁 Project Structure

Below is the complete folder and file structure of the project:

```
chatbot-llm-model/
├── app/                              # Main application directory
│   ├── core/                         # Core utilities and managers
│   │   ├── __init__.py              # Core module initializer
│   │   └── redis_manager.py         # Redis cache manager for session handling
│   │
│   ├── db/                          # Database configuration and models
│   │   ├── base.py                  # Database base configuration and session management
│   │   └── models.py                # Database ORM models (SQLAlchemy)
│   │
│   ├── models/                      # Pydantic models for request/response validation
│   │   ├── __init__.py              # Models module initializer
│   │   └── chat.py                  # Chat request/response schemas
│   │
│   ├── routers/                     # API route handlers
│   │   ├── __init__.py              # Routers module initializer
│   │   └── chat.py                  # Chat endpoint routes
│   │
│   ├── scripts/                     # Utility scripts and data files
│   │   ├── multilingual/            # Multilingual language support files
│   │   ├── __init__.py              # Scripts module initializer
│   │   ├── create_chathistory_table.py  # Database table creation script
│   │   ├── intents.json             # Predefined intents and responses data
│   │   ├── prompt.py                # LLM prompt templates and engineering
│   │   └── tag_processor.py         # Intent tag processing logic
│   │
│   ├── services/                    # Business logic and service layer
│   │   ├── __init__.py              # Services module initializer
│   │   ├── cache_service.py         # Caching service implementation
│   │   └── response_generator.py    # LLM response generation service
│   │
│   ├── __init__.py                  # App module initializer
│   ├── config.py                    # Application configuration settings
│   └── main.py                      # FastAPI application entry point
│
├── .gitignore                       # Git ignore file (excludes sensitive/unnecessary files)
├── demo.env                         # Example environment variables template
├── demo.json                        # Sample demo data/configuration
├── demo.py                          # Demonstration/testing script
├── requirements.txt                 # Python package dependencies
├── test.py                          # Unit tests and testing utilities
└── README.md                        # Project documentation (this file)
```

### Folder Descriptions

- **`app/`**: Contains the entire application logic organized in a modular structure
  - **`core/`**: Core utilities like Redis cache management
  - **`db/`**: Database layer with SQLAlchemy models and session configuration
  - **`models/`**: Pydantic models for API request/response validation
  - **`routers/`**: FastAPI route handlers for different endpoints
  - **`scripts/`**: Helper scripts, intent data, prompts, and database initialization
  - **`services/`**: Business logic including caching and response generation

- **Root Files**:
  - **`demo.env`**: Template for environment variables (copy to `.env` and configure)
  - **`demo.json`**: Sample configuration or demo data
  - **`demo.py`**: Quick demo script to test the chatbot
  - **`test.py`**: Testing script for the application
  - **`requirements.txt`**: All Python dependencies
  - **`.gitignore`**: Files and folders excluded from version control

---

## ⚙️ Installation

### Prerequisites
- Python **≥ 3.8** installed on your system
- pip (Python package manager)
- Redis server (optional, for caching)
- PostgreSQL/MySQL or SQLite (for database)

### Setup Steps

1. **Clone the repository:**
   ```bash
   git clone https://github.com/pravin-python/chatbot-llm-model.git
   cd chatbot-llm-model
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   ```bash
   cp demo.env .env
   ```
   Then edit `.env` file with your configuration:
   - Database connection strings
   - Redis connection (if using)
   - API keys for LLM services
   - Any other required credentials

5. **Initialize the database:**
   ```bash
   python app/scripts/create_chathistory_table.py
   ```

---

## 🚀 Usage

### Running the Application

Start the FastAPI server using Uvicorn:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at: **http://localhost:8000**

### API Documentation

Once the server is running, access the interactive API documentation:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Testing with the Demo Script

Run the demo script to test basic functionality:

```bash
python demo.py
```

### Running Tests

Execute the test suite:

```bash
python test.py
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. **Fork the repository** and create your feature branch:
   ```bash
   git checkout -b feature/amazing-feature
   ```

2. **Make your changes** and commit them:
   ```bash
   git commit -m "Add amazing feature"
   ```

3. **Push to your branch:**
   ```bash
   git push origin feature/amazing-feature
   ```

4. **Open a Pull Request** with a clear description of your changes

### Guidelines
- Follow PEP 8 coding standards
- Write clear commit messages
- Add tests for new features
- Update documentation as needed
- For issues or feature requests, use [GitHub Issues](https://github.com/pravin-python/chatbot-llm-model/issues)

---

## 📄 License

This project is released under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

## 👤 Owner & Maintainer

**GitHub**: [@pravin-python](https://github.com/pravin-python)

### Contact

For questions, suggestions, or collaboration:
- Open an issue on [GitHub Issues](https://github.com/pravin-python/chatbot-llm-model/issues)
- Contact the maintainer: [pravin-python](https://github.com/pravin-python)

---

## 📝 Additional Notes

### Environment & Configuration Files

- **`.env`**: Create this file from `demo.env` and add your actual credentials (never commit this to Git)
- **`intents.json`**: Contains predefined intents and responses. Customize this for your use case
- **Database**: The application supports SQLite (default), PostgreSQL, or MySQL. Configure in `.env`
- **Redis**: Optional but recommended for production to enable response caching

### Important Reminders

⚠️ **Never commit sensitive information** like API keys, passwords, or tokens to the repository

✅ **Always use the `.gitignore`** file to exclude sensitive files

🔒 **Keep your dependencies updated** for security patches

---

## 🌟 Acknowledgments

Thank you for checking out this project! If you find it helpful, please consider giving it a ⭐ on GitHub.

---

**Happy Coding! 🚀**
