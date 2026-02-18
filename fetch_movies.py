import json
import os
from datasets import load_dataset

print("Downloading movie data...")
dataset = load_dataset("vishnupriyavr/wiki-movie-plots-with-summaries", split="train")

movies_list = []
for i, row in enumerate(dataset.select(range(min(5000, len(dataset))))):
    movies_list.append({
        "id": i + 1,
        "title": row["Title"],
        "description": row["Plot"] 
    })

data_format = {"movies": movies_list}

print("Saving to data/movies.json...")
os.makedirs("data", exist_ok=True)

with open("data/movies.json", "w", encoding="utf-8") as f:
    json.dump(data_format, f, indent=2)

print(f"Done! You now have a movies.json file with {len(movies_list)} movies.")