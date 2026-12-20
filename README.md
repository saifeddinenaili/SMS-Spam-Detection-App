# SMS Spam Detection

A Machine Learning application for detecting spam SMS messages using Python, Scikit-learn, Streamlit, FastAPI, and Docker.

## Project Overview

This project classifies SMS messages into two categories:

- **HAM:** Legitimate messages.
- **SPAM:** Unwanted or fraudulent messages.

The trained Machine Learning model is exposed through a REST API built with FastAPI. A Streamlit web application provides an interactive interface for users to analyze messages.

## Architecture

```text
                 User
                  |
                  v
          Streamlit Application
             Port 8501
                  |
                  v
             FastAPI REST API
                Port 8000
                  |
                  v
          Trained ML Pipeline
                  |
                  v
           HAM / SPAM Result
```

Both applications are containerized using Docker and orchestrated with Docker Compose.

## Technologies

- Python
- Scikit-learn
- Pandas and NumPy
- Streamlit
- FastAPI
- Uvicorn
- Docker
- Docker Compose
- Jupyter Notebook

## Project Structure

```text
SMS-Spam-Detection-App/
├── api/
│   └── main.py
├── model/
│   └── sms_spam_model.pkl
├── screenshots/
├── app.py
├── notebook.ipynb
├── requirements.txt
├── Dockerfile.streamlit
├── Dockerfile.api
├── docker-compose.yml
├── .dockerignore
├── .gitignore
└── README.md
```

## Features

- SMS spam classification.
- Interactive Streamlit dashboard.
- Message analysis interface.
- Prediction history and CSV export.
- REST API with FastAPI.
- Automatic API documentation with Swagger UI.
- Docker containerization.
- Multi-container deployment with Docker Compose.

## Installation and Usage

### Requirements

- Python 3.10 or higher.
- Docker Desktop with Docker Compose.
- Git.

### Run with Docker

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/SMS-Spam-Detection-App.git
cd SMS-Spam-Detection-App
```

Build and start the services:

```bash
docker compose up --build -d
```

Check the containers:

```bash
docker compose ps
```

### Access the applications

- Streamlit: http://localhost:8501
- FastAPI: http://localhost:8000
- Swagger documentation: http://localhost:8000/docs

### Stop the services

```bash
docker compose down
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Health check |
| POST | `/predict` | Classify an SMS message |

Example request:

```json
{
  "message": "Congratulations! You have won a free prize."
}
```

## Screenshots

Add your application screenshots in the `screenshots/` folder.

### Dashboard
![Dashboard](screenshots/dashboard.png)

### SMS Analysis
![Analysis](screenshots/analysis.png)

### Prediction History
![History](screenshots/history.png)

### FastAPI Documentation
![FastAPI](screenshots/api.png)

### Docker Containers
![Docker](screenshots/docker.png)

## Machine Learning

The application uses a previously trained Scikit-learn model to classify messages. The original Jupyter Notebook contains the model development and training workflow.

## Future Improvements

- Automated testing.
- GitHub Actions CI/CD.
- Cloud deployment.
- Persistent prediction history.
- Improved model evaluation and monitoring.

## Author

SEIFEDDINE NAILI

 Network and Systems Engineering Student



---