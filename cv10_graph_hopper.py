#!/usr/bin/env python3
import requests

API_KEY = "be573a34-6779-4ce9-beb9-8e53fe147e76"
LOCATION_URL = "https://graphhopper.com/api/1/geocode"
ROUTE_URL = "https://graphhopper.com/api/1/route"


def get_location_from_str(location_str: str):
    r = requests.get("{}?q={}&key={}".format(LOCATION_URL, location_str, API_KEY))
    print(r.status_code)
    if r.status_code == 200:
        # print(r.json())
        location = r.json()["hits"][0]["point"]
        return "{},{}".format(location["lat"], location["lng"])
    else:
        return ""


def get_route(start: str, finish: str, type: str):
    r = requests.get(
        "{}?point={}&point={}&profile={}&key={}".format(
            ROUTE_URL, start, finish, type, API_KEY
        )
    )
    if r.status_code == 200:
        route = r.json()
        distance = float(route["paths"][0]["distance"]) / 1000
        time = route["paths"][0]["time"]
        time = float(time) / 1000 / 60 / 60
        instructions = route["paths"][0]["instructions"]
        instructions_text = []
        for turn in instructions:
            instructions_text.append(turn["text"])
        return (distance, time, instructions_text)

    else:
        return None


if __name__ == "__main__":
    start = get_location_from_str("Zilina,SK")
    finish = get_location_from_str("Banska Bystrica")
    type = "car"
    route_result = get_route(start, finish, type)
    if route_result == None:
        print("Fail")
    else:
        print(f"Distance: {route_result[0]}  Time:  {route_result[1]}")
        for i, turn in enumerate(route_result[2]):
            print("\t" + str(i + 1) + ". " + turn)
