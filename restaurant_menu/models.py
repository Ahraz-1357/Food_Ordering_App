from django.db import models
from django.contrib.auth.models import User  # built-in User model

# Create your models here.

MEAL_TYPE = (
    ('starters', 'Starters'),
    ('salads', 'Salads'),
    ('main_dishes', 'Main_Dishes'),
    ('desserts', 'Desserts')
)

STATUS = (
    (0, "Unavailable"),
    (1, "Available")
)
#these fields set the values in the databse field
class Item(models.Model):
    meal = models.CharField(max_length=1000, unique=True)#here we tell what is the name of our main meal
    description = models.CharField(max_length=2000)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    meal_type = models.CharField(max_length=200, choices=MEAL_TYPE)
    
    # ✅ FIXED LINE BELOW “When the User is deleted, set this field to NULL.”
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    
    status = models.IntegerField(choices=STATUS, default=1)# if the at dish is not available we set to 0
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.meal


