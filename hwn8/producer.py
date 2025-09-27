import os, json, random
from dotenv import load_dotenv
from faker import Faker
import pika
from mongoengine import connect
from models import Contact

load_dotenv()
connect(host=os.getenv("MONGO_URI"))

fake = Faker()

def publish_contact(channel, queue, cid):
    channel.basic_publish(exchange='', routing_key=queue,
                          body=json.dumps({"id": str(cid)}))

def main():
    params = pika.URLParameters(os.getenv("RABBIT_URL"))
    conn = pika.BlockingConnection(params)
    ch = conn.channel()
    ch.queue_declare(queue='email')
    ch.queue_declare(queue='sms')

    for _ in range(10):   # создаем 10 фейковых контактов
        preferred = random.choice(['email', 'sms'])
        c = Contact(
            full_name=fake.name(),
            email=fake.email(),
            phone=fake.phone_number(),
            preferred=preferred
        ).save()
        queue = preferred
        publish_contact(ch, queue, c.id)
        print(f"Отправлен в очередь {queue}: {c.id}")

    conn.close()

if __name__ == "__main__":
    main()
