Temperature API
A small FastAPI service that returns daily maximum temperatures for a city, using the free Open-Meteo API.

Run it
    pip install fastapi uvicorn requests
    uvicorn main:app --reload

Endpoints
* GET /health
* GET /cities/{name}/temps : daily max temperatures for the past 7 days and forecast
* GET /cities/{name}/stats : min, max and average of those temperatures

Example: http://127.0.0.1:8000/cities/Cairo/stats