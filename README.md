# Stress Analyzer

### **Frontend**
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)

### **Backend & API**
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Requests](https://img.shields.io/badge/Requests-000000?style=for-the-badge&logo=python&logoColor=white)
![REST API](https://img.shields.io/badge/REST_API-005571?style=for-the-badge&logo=rest&logoColor=white)

### **Data & ML**
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)

### **Data Visualization**
![Plotly Express](https://img.shields.io/badge/Plotly%20Express-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Graph Objects](https://img.shields.io/badge/Graph%20Objects-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Charts](https://img.shields.io/badge/Charts-FF6384?style=for-the-badge&logo=chart.js&logoColor=white)

### **Development & Tools**
![VS Code](https://img.shields.io/badge/VS%20Code-007ACC?style=for-the-badge&logo=visual-studio-code&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

### **Style & Format**
![Markdown](https://img.shields.io/badge/Markdown-000000?style=for-the-badge&logo=markdown&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3%20Custom-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![Responsive Design](https://img.shields.io/badge/Responsive%20Design-FF6B6B?style=for-the-badge&logo=responsive&logoColor=white)

## 🎯 Overview

**Stress Analyzer** is a application for real-time biometric stress analysis. This application combines machine learning predictions with interactive visualizations to provide comprehensive stress assessment based on physiological parameters.

### Key Highlights
- **Real-time ML Predictions**: Instant stress level analysis (0-5 scale)
- **Interactive Dashboard**: Professional dark theme with real-time visualizations
- **Comprehensive Analytics**: Trend analysis, feature importance, and historical tracking

## ✨ Features

### 🎨 **Professional UI/UX**
- **Modern Dark Theme**: Professional interface with gradient accents
- **Responsive Design**: Fully responsive across all devices
- **Interactive Charts**: Real-time updates with Plotly visualizations
- **Intuitive Navigation**: Tab-based interface with clear information hierarchy

### 📊 **Advanced Analytics**
- **Stress Level Prediction**: ML-powered analysis from biometric data
- **Biometric Monitoring**: Track heart rate, sleep, snoring, and temperature
- **Trend Analysis**: Historical data tracking and pattern recognition
- **Feature Importance**: Identify key stress contributors
- **Personalized Insights**: Actionable recommendations based on analysis

### 🔧 **Technical Excellence**
- **FastAPI Backend**: High-performance Python API for ML predictions
- **Streamlit Frontend**: Interactive dashboard with real-time updates
- **Modular Architecture**: Clean separation of concerns

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Git (for cloning)

### Installation
### Clone the repository
```bash
git clone https://github.com/aishu18-github/Stress-Analyzer.git
cd Stress-Analyzer
```
### Create virtual environment
```bash
python -m venv venv
```
### Activate virtual environment
```bash
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Install dependencies
```bash
pip install -r requirements.txt
```
Running the Application
Start the Backend Server (in Terminal 1):

```bash
python app.py
uvicorn main:app --reload --port 8000
```
Start the Dashboard (in Terminal 2):

```bash
# Navigate to frontend folder
cd frontend
streamlit run stress_app.py
```
