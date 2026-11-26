import requests
from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/cities/{name}/temps")
def temps(name: str):
    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": name, "count": 1},
    ).json()
    if "results" not in geo:
        raise HTTPException(status_code=404, detail="City not found")
    city = geo["results"][0]
    weather = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": city["latitude"],
            "longitude": city["longitude"],
            "daily": "temperature_2m_max",
            "timezone": "auto",
            "past_days": 7,
        },
    ).json()
    return {
        "city": city["name"],
        "dates": weather["daily"]["time"],
        "max_temps": weather["daily"]["temperature_2m_max"],
    }

@app.get("/cities/{name}/stats")
def stats(name: str):
    data = temps(name)
    values = data["max_temps"]
    return {
        "city": data["city"],
        "min": min(values),
        "max": max(values),
        "average": round(sum(values) / len(values), 1),
    }