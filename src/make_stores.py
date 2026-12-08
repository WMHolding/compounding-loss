"""Write the arm A stores. Usage: python src/make_stores.py > data/stores.jsonl"""
import json

from details import store

for seed in range(20):
    print(json.dumps({"store": seed, "details": store(20, seed)}))
