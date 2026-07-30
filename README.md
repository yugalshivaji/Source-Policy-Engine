*Created with [AIPRM Prompt "Readme Generator | Markdown Format | GitHub."](https://www.aiprm.com/prompts/softwareengineering/text-editor/1794387468406222848/)*

# 🌍 Delhi Air Quality Analytics

## AI-Powered Source Apportionment & Policy Recommendation System

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge\&logo=fastapi\&logoColor=white)
![Gemini](https://img.shields.io/badge/Google-Gemini%202.5%20Flash-4285F4?style=for-the-badge\&logo=google)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-7952B3?style=for-the-badge\&logo=bootstrap)
![Chart.js](https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge\&logo=chartdotjs)
![License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)

</p>

---

## 📖 About The Project

**Delhi Air Quality Analytics** is an AI-powered environmental intelligence platform designed to analyze pollution sources across Delhi's air quality monitoring stations.

Unlike traditional dashboards that only display AQI values, this system combines **Artificial Intelligence**, **live web intelligence**, and **station-specific environmental knowledge** to identify the probable contributors behind pollution and generate actionable policy recommendations.

The application provides decision-makers with a clean government-inspired dashboard capable of delivering:

* 📊 Source Contribution Analysis
* 🤖 AI Generated Environmental Insights
* 📰 Live News-Based Contextual Intelligence
* 🏛 Policy Recommendations
* 📈 Interactive Visual Analytics

---

# 🚀 Why This Project?

Air pollution is one of India's biggest environmental challenges.

Most existing dashboards answer only one question:

> **"How polluted is the air?"**

This project goes one step further.

It answers:

* **Why is pollution increasing?**
* **Which sources are contributing the most?**
* **What should authorities do immediately?**

The system transforms environmental data into actionable intelligence using Generative AI.

---

# ✨ Key Features

## 🌐 Smart Monitoring Station Selection

Choose from multiple Delhi monitoring stations and instantly generate AI-powered pollution analysis.

---

## 🤖 AI Powered Analysis

Uses **Google Gemini 2.5 Flash** to generate:

* Pollution explanation
* Source apportionment
* Environmental assessment
* Policy recommendations

---

## 📰 Live News Integration

The backend searches the internet for recent environmental updates related to the selected station and uses them as contextual knowledge before generating the report.

---

## 📊 Dynamic Source Contribution Visualization

Interactive horizontal charts display estimated contribution from:

* Vehicular Emissions
* Road Dust
* Construction Activities
* Industrial Sources
* Waste Burning
* Local Environmental Factors

---

## 🏛 Intelligent Policy Recommendation Engine

Generates practical recommendations such as:

* Dust suppression
* Traffic diversion
* Construction monitoring
* Waste management
* Enforcement strategies

---

## 🎨 Government Inspired Dashboard

Features:

* Responsive UI
* Official color palette
* Smooth animations
* Interactive cards
* Clean typography
* Mobile friendly interface

---

# 🏗 System Architecture

```text
                User
                  │
                  ▼
        HTML + Bootstrap Dashboard
                  │
          REST API Requests
                  │
                  ▼
             FastAPI Backend
                  │
      ┌───────────┴───────────┐
      │                       │
      ▼                       ▼
DuckDuckGo Search      Gemini 2.5 Flash
      │                       │
      └───────────┬───────────┘
                  ▼
      AI Generated JSON Response
                  │
                  ▼
     Interactive Dashboard & Charts
```

---

# 📂 Project Structure

```text
Delhi-Air-Quality-Analytics/
│
├── index.html
│
└── backend/
    ├── main.py
    └── requirements.txt
```

---

# 🛠 Technology Stack

## Frontend

* HTML5
* CSS3
* Bootstrap 5
* Bootstrap Icons
* Chart.js
* Google Fonts

---

## Backend

* Python
* FastAPI
* Uvicorn
* Python Dotenv
* DuckDuckGo Search

---

## Artificial Intelligence

* Google Gemini 2.5 Flash

---

## Deployment

* GitHub Pages
* Render

---

# 🧠 AI Workflow

```text
Select Monitoring Station
            │
            ▼
Retrieve Local Pollution Sources
            │
            ▼
Fetch Live Environmental News
            │
            ▼
Generate AI Prompt
            │
            ▼
Gemini 2.5 Flash Analysis
            │
            ▼
Structured JSON Response
            │
            ▼
Dashboard Visualization
```

---

# 📡 REST API

## Get Monitoring Stations

```http
GET /api/stations
```

Returns:

```json
{
  "stations":[
      "ANAND_VIHAR",
      "DWARKA",
      "ITO"
  ]
}
```

---

## Get Pollution Analysis

```http
GET /api/pollution-data?station=ANAND_VIHAR
```

Example Response

```json
{
    "station":"ANAND_VIHAR",
    "timestamp":"2026-07-30 11:40",
    "chart_data":[
        {
            "label":"Road Dust",
            "value":32
        }
    ],
    "analysis":"Traffic congestion and ongoing construction are major contributors...",
    "recommendations":[
        "...",
        "...",
        "..."
    ]
}
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/YugalOfficial/Delhi-Air-Quality-Analytics.git

cd Delhi-Air-Quality-Analytics
```

---

## Install Dependencies

```bash
cd backend

pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env`

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

## Run Backend

```bash
uvicorn main:app --reload
```

Server

```
http://localhost:8000
```

---

## Configure Frontend

Inside **index.html**

```javascript
let API_BASE_URL="https://your-render-service.onrender.com";
```

---

# 🚀 Deployment

## Backend

Deploy on **Render**

Environment Variable

```
GEMINI_API_KEY
```

Start Command

```bash
uvicorn main:app --host 0.0.0.0 --port 10000
```

---

## Frontend

Deploy **index.html** using GitHub Pages.

Update

```javascript
API_BASE_URL
```

to your deployed backend URL.

---

# 📍 Supported Monitoring Stations

The application currently supports major Delhi monitoring stations including:

* Alipur
* Anand Vihar
* Ashok Vihar
* Aya Nagar
* Bawana
* Burari Crossing
* Chandni Chowk
* DTU
* Dwarka
* IGI T3
* ITO
* Jahangirpuri
* Lodhi Road
* Mundka
* Najafgarh
* Narela
* NSUT Dwarka
* Okhla
* Patparganj
* Punjabi Bagh
* Rohini
* RK Puram
* Siri Fort
* Sonia Vihar
* Sri Aurobindo Marg
* Wazirpur

and several more.

---

# 📊 Data Sources

This platform intelligently combines:

* Station-specific pollution datasets
* Live environmental news
* AI reasoning
* Known pollution factors
* Environmental best practices

to produce meaningful insights instead of raw numbers.

---

# 🔒 Error Handling

The application gracefully manages:

* Missing API keys
* AI failures
* Network issues
* Search engine failures
* Backend downtime
* Invalid station requests

Fallback mechanisms ensure uninterrupted user experience.

---

# 🌟 Future Roadmap

* ✅ Historical AQI Trends
* ✅ Interactive Pollution Heatmaps
* ✅ GIS Integration
* ✅ Satellite Imagery
* ✅ Real-time Sensor Integration
* ✅ AQI Forecasting
* ✅ PDF Report Generation
* ✅ Multi-city Support
* ✅ User Authentication
* ✅ Administrative Dashboard

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create your feature branch.

```bash
git checkout -b feature/AmazingFeature
```

3. Commit your changes.

```bash
git commit -m "Add AmazingFeature"
```

4. Push to GitHub.

```bash
git push origin feature/AmazingFeature
```

5. Open a Pull Request.

---

# 📜 License

This project is licensed under the **MIT License**.

Feel free to use, modify, and distribute with proper attribution.

---

# 💡 Project Highlights

✔ AI Powered Environmental Intelligence

✔ Live News Assisted Pollution Analysis

✔ FastAPI REST Backend

✔ Responsive Government Style Dashboard

✔ Dynamic Source Contribution Charts

✔ Gemini AI Integration

✔ Render Ready Backend

✔ GitHub Pages Compatible

✔ Clean and Modular Architecture

✔ Beginner Friendly Codebase

---

# 👨‍💻 Author

## **Yugal**

AI Developer • Full Stack Developer • Software Engineer

Passionate about building AI-powered applications, intelligent automation systems, and impactful software solutions that bridge technology with real-world challenges.

---

# ⭐ If You Like This Project

If this project helped or inspired you, please consider giving it a ⭐ on GitHub.

Your support motivates future open-source development.

---

<p align="center">
<b>Building Intelligent Solutions for a Better Tomorrow.</b>

Made with ❤️ by <b>Yugal</b>

</p>
