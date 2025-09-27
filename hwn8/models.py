from mongoengine import Document, StringField, DateTimeField, ReferenceField, BooleanField, ListField
import datetime

class Author(Document):
    fullname = StringField(required=True, unique=True)
    born_date = StringField()
    born_location = StringField()
    description = StringField()

class Quote(Document):
    tags = ListField(StringField())
    author = ReferenceField(Author, required=True)
    quote = StringField(required=True)

class Contact(Document):
    full_name = StringField(required=True)
    email = StringField(required=True)
    phone = StringField()
    preferred = StringField(choices=['email', 'sms'], default='email')
    message_sent = BooleanField(default=False)
    created_at = DateTimeField(default=datetime.datetime.utcnow)
