from django.db import models
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.utils.text import slugify

# Create your models here.

class Sport(models.Model):
    sport_name = models.CharField(max_length=100, unique=True)  

    def __str__(self):
        return self.sport_name

class Country(models.Model):
    CONTINENTS = [  
        ('africa', 'Africa'),
        ('europe', 'Europe'),
        ('asia', 'Asia'),
        ('south_america', 'South America'),
        ('north_america', 'North America'),
        ('global', 'Global'),
    ]
    country_name = models.CharField(max_length=100, unique=True)  
    continent = models.CharField(max_length=30, choices=CONTINENTS)

    def __str__(self):
        return self.country_name

    class Meta:
        verbose_name = 'Country'
        verbose_name_plural = 'Countries'

class League(models.Model):
    league_name = models.CharField(max_length=100, unique=True)  
    country_name = models.ForeignKey(Country, on_delete=models.PROTECT, related_name='leagues')
    sport_name = models.ForeignKey(Sport, on_delete=models.PROTECT, related_name='leagues')

    def __str__(self):
        return self.league_name

    class Meta:
        verbose_name = 'League'
        verbose_name_plural = 'Leagues'

class Match(models.Model):
    home_team_name = models.CharField(max_length=50)  
    away_team_name = models.CharField(max_length=50)
    league_name = models.ForeignKey(League, on_delete=models.PROTECT)  
    match_day_time = models.DateTimeField() 
    home_team_score = models.IntegerField(null=True, blank=True)  
    away_team_score = models.IntegerField(null=True, blank=True)
    match_slug = models.SlugField(max_length=200)

    def __str__(self):
        return f"{self.home_team_name} vs {self.away_team_name}"
    
    def save(self, *args, **kwargs):
        if not self.match_slug:
            self.match_slug = slugify(f"{self.home_team_name}--vs--{self.away_team_name}")
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'Match'
        verbose_name_plural = 'Matches'

class Prediction(models.Model):
    prediction_name = models.CharField(max_length=25, unique=True) 
    description = models.TextField()  

    def __str__(self):
        return self.prediction_name

    class Meta:
        verbose_name = 'Prediction'
        verbose_name_plural = 'Predictions'

class Likes(models.Model):
    user = models.ForeignKey(User, on_delete=models.PROTECT, related_name='likes')
    prediction = models.ForeignKey(Prediction, on_delete=models.CASCADE, related_name='likes')  
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='likes')  

    class Meta:
        unique_together = ('user', 'prediction', 'match') 
        verbose_name = 'Like'
        verbose_name_plural = 'Likes'

class Userpreferences(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    default_sport = models.ForeignKey(Sport, on_delete=models.PROTECT)
