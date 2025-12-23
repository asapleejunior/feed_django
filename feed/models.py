from django.db import models
#Importation User
from django.contrib.auth.models import User

# Create your models here.
class Message(models.Model):
    content = models.CharField(max_length=200) #Charfield champ string avec maxlength maximum de caratctères
    created_at = models.DateTimeField(auto_now_add=True) #date d'aujourd'hui
    user = models.ForeignKey(User, on_delete=models.CASCADE) #utilisateur importé de django
    #tous les messages de l'utilisateur sont supprimés si il est supprimé lui mm
    response_to = models.ForeignKey('self', on_delete=models.PROTECT,null=True)
