import argparse

import requests

parser = argparse.ArgumentParser()
parser.add_argument("--la", type=float, default=42, help="Latitude")
parser.add_argument("--lo", type=float, default=23, help="Longitude")
parser.add_argument(
    "--variable",
    type=str,
    default="temperature_2m",
    choices=["temperature_2m", "precipitation"],
    help="Which weather quantity",
)
args = parser.parse_args()

r = requests.get(
    "https://api.open-meteo.com/v1/forecast",
    params={
        "latitude": args.la,
        "longitude": args.lo,
        "current": args.variable,
    },
)


result = r.json()

temperature = str(result["current"][args.variable])
unit = str(result["current_units"][args.variable])

print(temperature + unit)
