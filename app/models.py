from django.db import models

class ProductModel(models.Model):
    name = models.CharField(max_length=100, verbose_name="Модель продукта")
    description = models.TextField(blank=True, null=True, verbose_name="Описание")

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название продукта")
    model = models.ForeignKey(ProductModel, on_delete=models.CASCADE, related_name='products', verbose_name="Модель")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Создано")

    def __str__(self):
        return self.name

