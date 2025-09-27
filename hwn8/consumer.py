import os, json
from dotenv import load_dotenv
import pika
from mongoengine import connect
from models import Contact

load_dotenv()
connect(host=os.getenv("MONGO_URI"))

def process(ch, method, properties, body):
    data = json.loads(body)
    cid = data['id']
    contact = Contact.objects(id=cid).first()
    if contact:
        print(f"Имитация отправки {contact.preferred.upper()} -> {contact.full_name}")
        contact.update(message_sent=True)
    ch.basic_ack(delivery_tag=method.delivery_tag)
