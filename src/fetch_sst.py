import requests
import json
import logging
from datetime import datatime
import os

def fetch_sst
  url = (
    "https://www.star.nesdis.noaa.gov/pub/socd/mecb/crw/data/5km/v3.1_op/nc/v1.0/daily/sst/"
  )

    try:
    reponse = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
  except Exception as e:
    logging.error(f"{datetime.now()}) - API Error: {e}")
    return None

def save_to_bronze(data):
  os.makedirs("data/bronze", exist_ok=True)
  filename = datetime.now().strftime("%Y-%m-%d.json")
  filepath = os.path.join("data/bronze", filename)
  with open(filepath, "w") as f:
    json.dump(data, f, indent=2)
  print(f"[OK] Raw SST saved {filepath}")

def main():
  print("Fetching SST data...")
  weather = fetch_sst()
  if weather:
    save_to_bronze(sst)
  else:
    print("No data received. Check logs for details.")
if __name__  == "__main__":
  main()
