from django.db import models

# Create your models here.

class Brand(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom


class Laptop(models.Model):
    model = models.CharField(max_length=100)
    ram = models.IntegerField()
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)

    def __str__(self):
        return self.model


class Stock(models.Model):
    laptop = models.ForeignKey(Laptop, on_delete=models.CASCADE)
    soni = models.IntegerField()

    def __str__(self):
        return f"{self.laptop} ({self.soni} dona)"