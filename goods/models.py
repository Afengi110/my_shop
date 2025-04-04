from django.db import models
from django.core.validators import MinValueValidator

class Etblaptop(models.Model):
    brand=models.CharField('brand',max_length=50)
    laptop_name=models.CharField('name',max_length=200)
    price=models.IntegerField('price',validators=[MinValueValidator(0)])
    rating=models.DecimalField('rating', max_digits=10,decimal_places=2)
    image=models.ImageField(upload_to='main/img/laptop/')

    def __str__(self):
        return self.laptop_name

class Console(models.Model):
    con_creator=models.CharField('creator',max_length=50)
    console_name=models.CharField('console',max_length=200)
    price=models.IntegerField('price',validators=[MinValueValidator(0)])
    rating=models.DecimalField('rating',max_digits=10,decimal_places=2 )
    characteristics=models.CharField(' characteristics',max_length=500)
    image = models.ImageField(upload_to='main/img/console/')
    def __str__(self):
        return self.console_name

class Myphone(models.Model):
    phone_creator=models.CharField('creator',max_length=50)
    phone_name=models.CharField('console',max_length=200)
    price=models.IntegerField('price',validators=[MinValueValidator(0)])
    rating=models.DecimalField('rating',max_digits=10,decimal_places=2 )
    characteristics=models.CharField('characteristics',max_length=500)
    image = models.ImageField(upload_to='main/img/phone/')
    def __str__(self):
        return self.phone_name