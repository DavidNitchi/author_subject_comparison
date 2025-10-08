import requests
import json

response = requests.get("https://openlibrary.org/authors/OL2622837A/works.json?")
data = response.json()
for k in data:
    print(k)
    print(data[k])

def make_json(url, out_name):
    subjs_dict = {}
    response = requests.get(url)
    data = response.json()
    for book in data['entries']:
        #print(book)
        print("subjects" in book)
        if "subjects" not in book:
            print("missing subjects")
            continue
        subjs = book['subjects']
        for s in subjs:
            if s not in subjs_dict:
                subjs_dict[s] = 0
            subjs_dict[s] += 1
    with open(out_name, "w") as f:
        json.dump(subjs_dict, f)

make_json("https://openlibrary.org/authors/OL19981A/works.json?limit=100", "stephen_king_subjects.json",)