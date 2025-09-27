import json, os
from dotenv import load_dotenv
from mongoengine import connect
from models import Author, Quote

load_dotenv()
connect(host=os.getenv("MONGO_URI"))

def load_authors():
    with open('authors.json', encoding='utf-8') as f:
        for a in json.load(f):
            Author(**a).save()

def load_quotes():
    with open('qoutes.json', encoding='utf-8') as f:
        for q in json.load(f):
            author = Author.objects(fullname=q['author']).first()
            if author:
                Quote(tags=q['tags'], author=author, quote=q['quote']).save()

if __name__ == "__main__":
    load_authors()
    load_quotes()
    print("Данные загружены.")
