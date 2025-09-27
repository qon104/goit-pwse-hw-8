import os, re
from dotenv import load_dotenv
from mongoengine import connect
from models import Quote, Author
import redis
import json

load_dotenv()
connect(host=os.getenv("MONGO_URI"))
r = redis.from_url(os.getenv("REDIS_URL"))

def cache_get(key):
    val = r.get(key)
    return json.loads(val) if val else None

def cache_set(key, data):
    r.set(key, json.dumps(data, ensure_ascii=False), ex=3600)

def find_by_name(name_part):
    regex = re.compile(name_part, re.IGNORECASE)
    authors = Author.objects(fullname=regex)
    return [q.quote for q in Quote.objects(author__in=authors)]

def find_by_tag(tag_part):
    regex = re.compile(tag_part, re.IGNORECASE)
    return [q.quote for q in Quote.objects(tags=regex)]

def find_by_tags(tags):
    return [q.quote for q in Quote.objects(tags__in=tags)]

def main():
    while True:
        cmd = input(">>> ").strip()
        if cmd == "exit":
            break

        if cmd.startswith("name:"):
            val = cmd[5:]
            key = f"name:{val.lower()}"
            res = cache_get(key) or find_by_name(val)
            cache_set(key, res)
            print(*res, sep="\n")

        elif cmd.startswith("tag:"):
            val = cmd[4:]
            key = f"tag:{val.lower()}"
            res = cache_get(key) or find_by_tag(val)
            cache_set(key, res)
            print(*res, sep="\n")

        elif cmd.startswith("tags:"):
            tags = cmd[5:].split(",")
            print(*find_by_tags(tags), sep="\n")
        else:
            print("Неизвестная команда.")

if __name__ == "__main__":
    main()
