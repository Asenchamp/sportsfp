from django.contrib import admin
from . import models
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

class CustomUserAdmin(UserAdmin):
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'date_joined')

admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

# Register your models here.
class SportAdmin(admin.ModelAdmin):
    model = models.Sport
    filter_horizontal = ()

    list_filter = ('sport_name',)

class LeagueAdmin(admin.ModelAdmin):
    model = models.League
    filter_horizontal = ()

    list_filter = ('league_name','country_name','sport_name')

    search_fields = ('league_name','country_name','sport_name')


admin.site.register(models.Sport, SportAdmin)
admin.site.register(models.Country)
admin.site.register(models.League, LeagueAdmin)
admin.site.register(models.Match)
admin.site.register(models.Prediction)
admin.site.register(models.Likes)
admin.site.register(models.Userpreferences)
