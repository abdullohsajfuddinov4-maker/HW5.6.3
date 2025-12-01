from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class medin_in(models.Model):
    country = models.CharField(max_length=100)
    def __str__(self):
        return self.country


class Produkt(models.Model):
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    medin_in = models.ForeignKey(medin_in, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)


    def __str__(self):
        return self.name
