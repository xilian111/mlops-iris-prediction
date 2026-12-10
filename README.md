# Iris Flower Prediction — MLOps Project

## Project overview

This project was developed as part of the MLOps course of the Master 2 SISE at Université Lumière Lyon 2.

The objective is to develop and deploy a full-stack machine learning application that predicts Iris flower species based on four morphological measurements.

## Technologies

- Python
- Scikit-learn
- Joblib
- FastAPI
- Streamlit
- MongoDB
- Docker and Docker Compose
- uv

## Architecture

The application consists of three containerized services:

- **Client:** Streamlit interface for user input and prediction visualization.
- **Server:** FastAPI backend responsible for input validation and model inference.
- **Database:** MongoDB for basic data storage and retrieval.

The machine learning model is trained offline and saved as `model.pkl`. Docker Compose manages the three services and their communication.

## Project structure

```text
mlops-td/
├── client/
│   ├── app.py
│   ├── Dockerfile
│   ├── pyproject.toml
│   └── uv.lock
├── server/
│   ├── app.py
│   ├── train.py
│   ├── model.pkl
│   ├── Dockerfile
│   ├── pyproject.toml
│   └── uv.lock
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Installation and execution

Prerequisites: Docker and Docker Compose.

From the project root directory, run:

```bash
docker compose up --build -d
```

Check the service status:

```bash
docker compose ps
```

Open the application:

- Streamlit: http://localhost:8501
- FastAPI documentation: http://localhost:8000/docs

## Prediction example

Enter the following measurements in centimeters:

| Feature | Value |
|---|---:|
| Sepal length | 5.1 |
| Sepal width | 3.5 |
| Petal length | 1.4 |
| Petal width | 0.2 |

Expected prediction: `setosa`.

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Test backend availability |
| POST | `/predict` | Predict an Iris flower species |
| GET | `/add/{fruit}` | Insert a fruit record into MongoDB |
| GET | `/list` | Retrieve stored fruit records |

## Validation

The following functionalities have been successfully tested locally:

- Docker image construction
- Multi-container deployment
- Machine learning prediction through FastAPI
- Streamlit and FastAPI communication
- MongoDB data insertion and retrieval
- End-to-end prediction through the Streamlit interface

## Limitations and future improvements

MongoDB currently stores demonstration fruit records rather than machine learning prediction history.

Future improvements could include prediction logging, automated testing, model monitoring, and cloud deployment.

## Stop the application

```bash
docker compose down
```