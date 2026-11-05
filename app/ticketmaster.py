"""Ticketmaster Discovery API client (Phase 2).

Docs:
- https://developer.ticketmaster.com/products-and-docs/apis/discovery-api/v2/#search-events-v2
"""
from urllib.parse import urlencode
from flask import current_app
import requests

SEARCH_URL="https://app.ticketmaster.com/discovery/v2/events"

def search_events(artist_name, state_code):
    """Return a list of {"id", "name", "venue", "date", "url", "city"} dicts."""
    response = requests.get(
        SEARCH_URL,
        params = {
            "apikey": current_app.config["TICKETMASTER_API_KEY"],
            "keyword": artist_name,
            "stateCode": state_code
        }
    )
    response.raise_for_status()
    data = response.json()
    return [{
        "name": event["name"], 
        "id": event["id"], 
        "url": event["url"],
        "date": event["dates"]["start"]["localDate"],
        "venue": event["_embedded"]["venues"][0]["name"],
        "city": event["_embedded"]["venues"][0]["city"]["name"]
    } for event in data.get("_embedded", {}).get("events", [])]
