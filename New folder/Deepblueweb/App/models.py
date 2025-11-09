from django.db import models
from django.contrib.auth.models import User
from .summarizer import summarizer


# Create your models here.

class MeetingModel(models.Model):
    notes = models.TextField() 
    summary =  models.TextField()
    title = models.CharField(max_length=50)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    
    def save(self,*args,**kwargs):
        summ = summarizer(self.notes)
        print("inside model.save ")
        print(summ)
        self.summary = summ
        #self.summary = "Summary"
        super().save(*args,**kwargs)
