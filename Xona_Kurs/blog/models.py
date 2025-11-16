from django.db import models

# Create your models here.

class Xona(models.Model):
    ism = models.CharField(max_length=255)
    sigimi = models.PositiveIntegerField()

    def __str__(self):
        return self.ism


class Kurs(models.Model):
    DARS_DAVOMIYLIK_CHOICES = [
        (45, "45 daqiqa"),
        (60, "60 daqiqa"),
        (90, "90 daqiqa"),
        (120, "120 daqiqa"),
    ]

    DAVOMIYLIK_OY_CHOICES = [
        (3, "3 oy"),
        (6, "6 oy"),
        (9, "9 oy"),
    ]

    ism = models.CharField(max_length=255)
    kurs_kodi = models.CharField(max_length=50, unique=True)
    dars_davomiyligi = models.IntegerField(choices=DARS_DAVOMIYLIK_CHOICES)
    davomiyligi_oy = models.IntegerField(choices=DAVOMIYLIK_OY_CHOICES)
    narx = models.DecimalField(max_digits=12, decimal_places=2)
    izoh = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.ism