from consumer_template import process
import os
import pika
from dotenv import load_dotenv

load_dotenv()
params = pika.URLParameters(os.getenv("RABBIT_URL"))
conn = pika.BlockingConnection(params)
ch = conn.channel()
ch.queue_declare(queue='email')
ch.basic_qos(prefetch_count=1)
ch.basic_consume(queue='email', on_message_callback=process)
print(" [*] Ожидание email сообщений. CTRL+C для выхода.")
ch.start_consuming()
