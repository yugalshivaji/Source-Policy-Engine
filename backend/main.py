import os
from dotenv import load_dotenv
import json
import logging
from datetime import datetime
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import google.generativeai as genai
from duckduckgo_search import DDGS

load_dotenv()
# --- CONFIGURATION ---
# Get API Key from Render Environment Variables
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    print("WARNING: GEMINI_API_KEY not found. Please set it in Render Dashboard.")
else:
    genai.configure(api_key=GEMINI_API_KEY)

app = FastAPI()

# --- CORS CONFIGURATION (CRITICAL FOR GITHUB PAGES) ---
# This allows your frontend (hosted anywhere) to talk to this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace "*" with your GitHub Pages URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# --- STATIC DATA: KNOWN LOCAL SOURCES ---
STATION_DATA = {
    "ANAND_VIHAR": ["Exit Road of Bus Station", "Bus Stoppage", "Commuting buses", "Heavy Dust Deposition", "NCRTC Construction", "Broken Divider Crossing"],
    "ASHOK_VIHAR": ["Wazirpur Ind. Area Dust", "Garbage Burning Keshavpuram", "Traffic Congestion", "Metro Construction Dust"],
    "BAWANA": ["UER-2 Project Construction", "Garbage Dumping Valmiki Hospital", "Industrial Area Road Dust"],
    "DWARKA": ["C&D Dust", "Traffic Congestion", "GPRA Colony Construction", "CRPF HQ Construction"],
    "JAHANGIRPURI": ["DJB STP Construction", "Road Dust Okhla Vihar", "Garbage Dumping Jasola", "WTE Plant"],
    "MUNDKA": ["UER-II Construction", "RMC Plant Operation", "Potholes Rohtak Highway", "Traffic Congestion"],
    "NARELA": ["ITI Narela Construction", "Wood Fuel Usage", "Heavy Truck Movement", "DDA Housing Project"],
    "OKHLA": ["Road Dust", "C&D Waste Dumping", "WTE Plant Emissions"],
    "PUNJABI_BAGH": ["Moti Nagar Flyover Construction", "Traffic Congestion", "Potholes Club Road", "Ram Leela Ground Dust"],
    "R_K_PURAM": ["Sarojini Depot Repair", "Traffic Congestion", "Africa Avenue Congestion", "Netaji Nagar Redevelopment"],
    "ROHINI": ["Drain Emissions", "Hospital Construction", "Garbage Burning"],
    "VIVEK_VIHAR": ["Construction in Societies", "Road Dust Jhilmil Ind. Area", "Shahdara Flyover Waste"],
    "WAZIRPUR": ["Road Dust", "Garbage Burning", "Traffic Congestion"],
    "ALIPUR": ["Broken Roads", "Wood Burning", "Open Field Dust"],
    "AYA_NAGAR": ["Waste Dumping Main Road", "Road Dust Sunday Market", "Traffic Congestion"],
    "BURARI_CROSSING": ["Arunachal Bhawan Construction", "Nirankari Ground Dust", "Traffic Congestion"],
    "DTU": ["Heavy Traffic", "Garbage Burning", "Excavation Dust"],
    "IGI_T3": ["Dwarka Expressway Dust", "NH48 Traffic", "Museum Construction"],
    "ITO": ["Traffic Congestion", "Road Dust"],
    "JLN_STADIUM": ["Parking Congestion", "Clay Court Dust"],
    "LODHI_ROAD": ["Traffic Congestion Mausam Bhawan"],
    "MAJOR_DHYAN_CHAND_NATIONAL_STADIUM": ["Traffic High Court", "Clay Court Dust"],
    "NAJAFGARH": ["Brooming Dust", "C&D Dumping"],
    "NEHRU_NAGAR": ["GPRA Redevelopment", "Ashram Flyover Traffic", "Wood Fuel Usage"],
    "NSUT_DWARKA": ["Campus Construction", "Campus Brooming", "Vehicular Emissions"],
    "PATPARGANJ": ["Mother Dairy Road Dust", "Garbage Dumping", "Unpaved Parking"],
    "PUSA_CENTRAL": ["Road Dust", "Traffic Congestion"],
    "SHADIPUR": ["DTC Depot Dust", "Traffic Congestion", "Potholes"],
    "SIRIFORT": ["C&D Sites", "Parking Dust", "Service Road Dust"],
    "SONIA_VIHAR": ["Metro Construction", "Khajuri Chowk Traffic", "Pushta Road Congestion", "Greenfield Highway Construction"],
    "SRI_AUROBINDO_MARG": ["NITRD Construction", "Roadside Dust", "Traffic Signal Congestion"]
}

# --- HELPER FUNCTIONS ---

def get_live_news(station_name):
    """Searches specifically for the station + Delhi air pollution news."""
    query = f"{station_name} Delhi air pollution AQI source contribution news today"
    logger.info(f"Searching for: {query}")
    text = ""
    try:
        # DDGS is a free search tool
        results = DDGS().text(query, max_results=4)
        if results:
            for r in results:
                text += f"Title: {r['title']}\nSnippet: {r['body']}\n\n"
        else:
            text = "No specific news found for this station today."
    except Exception as e:
        logger.error(f"Search failed: {e}")
        text = "News search unavailable."
    return text

def analyze_station_data(station_name, news_text):
    """Generates specific data for the selected station."""
    
    # Get known local factors for context
    known_factors = STATION_DATA.get(station_name, ["General Traffic", "Road Dust", "Construction"])
    factors_str = ", ".join(known_factors)

    prompt = f"""
    You are an expert Environmental Data Analyst.
    
    TASK: Analyze air pollution for station: "{station_name}" in Delhi.
    TODAY'S DATE: {datetime.now().strftime("%Y-%m-%d")}
    
    CONTEXT (Known Local Sources for this station): {factors_str}
    
    LIVE NEWS SNIPPETS:
    {news_text}
    
    INSTRUCTIONS:
    1. Estimate the source contribution breakdown (%) for TODAY. Combine the 'Known Local Sources' with the 'Live News' to create a realistic estimate.
    2. Provide a short, specific analysis of why pollution is high/low at this station today.
    3. Generate 3 specific POLICY RECOMMENDATIONS for authorities to fix this specific station.
    4. enclose Sources Cited in Analysis link in asteric 
    OUTPUT FORMAT (Strict JSON, no markdown):
    {{
        "station": "{station_name}",
        "timestamp": "YYYY-MM-DD HH:MM",
        "chart_data": [
            {{"label": "Source Name", "value": 30}}
        ],
        "analysis": "Analysis paragraph here.",
        "recommendations": [
            "Recommendation 1",
            "Recommendation 2",
            "Recommendation 3"
        ]
    }}
    """
    
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)
        # Clean response to ensure it's pure JSON
        json_str = response.text.replace("```json", "").replace("```", "").strip()
        return json.loads(json_str)
    except Exception as e:
        logger.error(f"Gemini Error: {e}")
        # Fallback data if AI fails
        return {
            "station": station_name,
            "chart_data": [{"label": "Data Error", "value": 100}],
            "analysis": "Could not generate analysis. Please try again later.",
            "recommendations": ["Check API connection", "Retry request"]
        }

# --- ROUTES ---

@app.get("/api/stations")
async def get_stations():
    """Returns the list of supported stations."""
    return {"stations": sorted(list(STATION_DATA.keys()))}

@app.get("/api/pollution-data")
async def get_data(station: str = Query(..., description="The station name")):
    """Analyzes pollution for a specific station."""
    news_text = get_live_news(station)
    structured_data = analyze_station_data(station, news_text)
    return JSONResponse(content=structured_data)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
