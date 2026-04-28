from django.db import models
from django.contrib.auth.models import User


class Car(models.Model):
    brand = models.CharField(max_length=100, verbose_name='Марка')
    model = models.CharField(max_length=100, verbose_name='Модель')
    year = models.IntegerField(verbose_name='Год выпуска')
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Цена')
    description = models.TextField(verbose_name='Описание')
    seller = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='cars',
        verbose_name='Продавец'
    )

    def __str__(self):
        return f'{self.brand} {self.model}'


class Auction(models.Model):
    car = models.ForeignKey(
        Car,
        on_delete=models.CASCADE,
        related_name='auctions',
        verbose_name='Автомобиль'
    )
    start_price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Стартовая цена')
    min_price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Минимальная цена')
    end_time = models.DateTimeField(verbose_name='Дата окончания')
    status = models.CharField(max_length=50, default='active', verbose_name='Статус')

    def __str__(self):
        return f'Аукцион: {self.car}'


class Bid(models.Model):
    auction = models.ForeignKey(
        Auction,
        on_delete=models.CASCADE,
        related_name='bids',
        verbose_name='Аукцион'
    )
    buyer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='bids',
        verbose_name='Покупатель'
    )
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Ставка')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата ставки')

    def __str__(self):
        return f'{self.buyer} — {self.amount}'


class Feedback(models.Model):
    seller = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='received_feedback',
        verbose_name='Продавец'
    )
    buyer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='left_feedback',
        verbose_name='Покупатель'
    )
    rating = models.IntegerField(verbose_name='Оценка')
    comment = models.TextField(verbose_name='Комментарий')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата отзыва')

    def __str__(self):
        return f'{self.rating}/5 от {self.buyer}'