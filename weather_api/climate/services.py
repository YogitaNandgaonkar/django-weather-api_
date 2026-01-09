import requests
from .models import ClimateData

URL = "https://www.metoffice.gov.uk/pub/data/weather/uk/climate/datasets/Tmax/date/UK.txt"

MONTH_NAMES = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

def safe_float(value):
    try:
        return float(value)
    except (ValueError, TypeError):
        return None


def fetch_and_save_data():
    response = requests.get(URL)
    lines = response.text.splitlines()

    for line in lines:
        line = line.strip()

        # Skip headers, footers & empty lines
        if (
            not line
            or line.startswith("Year")
            or line.startswith("UK")
            or "Values" in line
            or "degrees" in line
        ):
            continue

        parts = line.split()

        # Year must be numeric
        if not parts[0].isdigit():
            continue

        year = int(parts[0])
        months = parts[1:13]

        for month, value in zip(MONTH_NAMES, months):
            ClimateData.objects.update_or_create(
                year=year,
                month=month,
                parameter="Tmax",
                region="UK",
                defaults={
                    "value": safe_float(value)
                }
            )
