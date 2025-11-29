from django.db import models
from django.utils.timezone import now


class Expense(models.Model):
    """
    Model reprezentujący pojedynczy wydatek w systemie.
    """


    CATEGORY_CHOICES = [
        ('FOOD', 'Jedzenie i Chemia'),
        ('TRANS', 'Transport i Paliwo'),
        ('ENT', 'Rozrywka i Kultura'),
        ('BILLS', 'Rachunki i Opłaty'),
        ('OTHER', 'Inne wydatki'),
    ]

    # Pola modelu
    title = models.CharField(
        max_length=200,
        verbose_name="Tytuł transakcji"
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Kwota (PLN)"
    )
    date = models.DateField(
        default=now,
        verbose_name="Data zakupu"
    )
    category = models.CharField(
        max_length=10,
        choices=CATEGORY_CHOICES,
        default='OTHER',
        verbose_name="Kategoria"
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="Dodatkowe notatki"
    )

    class Meta:
        verbose_name = "Wydatek"
        verbose_name_plural = "Ewidencja Wydatków"
        ordering = ['-date']

    def __str__(self):
        return f"{self.date} | {self.title} ({self.amount} zł)"