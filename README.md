# 🚨 AI Disaster Detection & Alert Dashboard

An AI-powered disaster monitoring platform that analyzes social media
reports using text and image inputs. The system classifies potential
disasters and generates AI-assisted situational reports for emergency
awareness.

------------------------------------------------------------------------

## 📌 Features

### 🧠 AI Disaster Classification

-   Detects disaster type using image + text inputs
-   Supports multiple disaster categories:
    -   Fire Disaster 🔥
    -   Water Disaster 🌊
    -   Infrastructure Damage 🏗️
    -   Land Disaster ⛰️
    -   Non‑Disaster ✅

### 📊 Real-Time Incident Dashboard

-   Displays incoming incident reports
-   Shows disaster type and confidence score
-   Tracks multiple incidents simultaneously

### 📝 AI Generated Situation Reports

-   Uses Gemini API to generate structured emergency summaries

### 🗺️ Incident Visualization

-   Dashboard includes map panel for incident visualization

### 📡 Full Stack Architecture

-   Frontend dashboard for reporting and monitoring
-   Backend ML service for disaster classification
-   REST API communication between components

------------------------------------------------------------------------

## 🧰 Tech Stack

### Backend

-   Python
-   FastAPI
-   TensorFlow / Keras
-   Pillow
-   Gemini API

### Frontend

-   Next.js
-   React
-   JavaScript
-   CSS

### Machine Learning

-   Convolutional Neural Networks (CNN)
-   Image preprocessing pipelines
-   Disaster classification models

------------------------------------------------------------------------

## 📂 Project Structure

AI-Disaster-Dashboard │ ├── backend │ ├── main.py │ ├── ml_core.py │ ├──
requirements.txt │ ├── models │ └── .env (ignored) │ ├── frontend │ ├──
pages │ ├── components │ ├── styles │ └── package.json │ └── README.md

------------------------------------------------------------------------

## ⚙️ Installation

### 1️⃣ Clone Repository

git clone https://github.com/YOUR_USERNAME/ai-disaster-dashboard.git

cd ai-disaster-dashboard

------------------------------------------------------------------------

## Backend Setup

cd backend

python -m venv .venv

Activate environment

Windows: .venv`\Scripts`{=tex}`\activate`{=tex}

Install dependencies

pip install -r requirements.txt

Run server

python -m uvicorn main:app --reload

Backend runs at

http://127.0.0.1:8000

API docs

http://127.0.0.1:8000/docs

------------------------------------------------------------------------

## Frontend Setup

cd frontend

npm install

Run development server

npm run dev

Open

http://localhost:3000/dashboard

------------------------------------------------------------------------

## Model Files

Trained model weights may not be included due to GitHub file size
limits.

Place model files inside:

backend/models/

------------------------------------------------------------------------

## Example Workflow

1.  User submits incident report from dashboard
2.  Text + image sent to FastAPI backend
3.  ML model classifies disaster type
4.  Gemini API generates detailed report
5.  Dashboard updates with new incident

------------------------------------------------------------------------

## Future Improvements

-   Real-time streaming from social media APIs
-   Geographic map integration using Leaflet or Mapbox
-   Disaster severity prediction
-   Multi-model ensemble for improved accuracy
-   Alert notification system

------------------------------------------------------------------------

## Author

Sameer

AI / ML Engineering Student
