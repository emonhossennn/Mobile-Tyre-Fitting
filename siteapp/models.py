from django.db import models
from django.core.validators import RegexValidator

class Content(models.Model):
    title=models.CharField(max_length=150)
    slug=models.SlugField(unique=True)
    summary=models.CharField(max_length=300)
    body=models.TextField(help_text='Plain text. Separate paragraphs with a blank line.')
    seo_title=models.CharField(max_length=70,blank=True)
    seo_description=models.CharField(max_length=160,blank=True)
    published=models.BooleanField(default=True)
    order=models.PositiveIntegerField(default=0)
    class Meta:
        abstract=True
        ordering=['order','title']
    def __str__(self): return self.title
class Service(Content):
    icon=models.CharField(max_length=10,default='01')
class Area(Content): pass
class Post(Content):
    created=models.DateTimeField(auto_now_add=True)
class Review(models.Model):
    name=models.CharField(max_length=100)
    quote=models.TextField()
    published=models.BooleanField(default=False,help_text='Confirm permission and accuracy before publishing.')
    order=models.PositiveIntegerField(default=0)
    class Meta: ordering=['order','id']
    def __str__(self): return self.name
class Business(models.Model):
    name=models.CharField(max_length=100,default='Tee4Tyre')
    phone=models.CharField(max_length=30,default='07958928033')
    phone_e164=models.CharField(max_length=16,default='+447958928033',validators=[RegexValidator(r'^\+[1-9]\d{7,14}$')])
    email=models.EmailField(default='tee4tyre24.7@gmail.com')
    whatsapp=models.CharField(max_length=16,blank=True,validators=[RegexValidator(r'^[1-9]\d{7,14}$')],help_text='Digits only; leave blank until confirmed.')
    hours=models.CharField(max_length=100,default='24 hours a day, 7 days a week')
    profile_url=models.URLField(max_length=1200,blank=True)
    def __str__(self): return self.name
