from django.core.management.base import BaseCommand
from sportspolls.models import Match, League, Prediction, Likes
from django.db import transaction, IntegrityError
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import datetime, timedelta
import random

usernames = [
    'fluffy_eagle862', 'calm_shadow739', 'golden_star214', 'wild_lion589',
    'fierce_falcon371', 'shiny_river524', 'quiet_forest918', 'sleepy_owl127',
    'curious_robot645', 'jolly_knight852', 'brave_hawk305', 'brilliant_sun984',
    'bold_tiger493', 'fuzzy_bunny750', 'witty_blaze612', 'silver_unicorn821',
    'brave_fox265', 'swift_cat430', 'orange_tiger91', 'fierce_ghost183',
    'yellow_owl726', 'purple_ninja657', 'mystic_ocean384', 'bold_fire847',
    'clever_dragon569', 'happy_galaxy108', 'calm_desert783', 'noisy_wolf532',
    'wise_wizard941', 'red_bear456', 'fluffy_wolf290', 'green_lion603',
    'clever_shadow348', 'shiny_comet777', 'sleepy_ocean412', 'brilliant_river951',
    'black_dragon236', 'fuzzy_ninja681', 'brave_tiger50', 'curious_fox319',
    'pink_unicorn444', 'ancient_hawk287', 'brown_bear721', 'golden_cat990',
    'silly_ghost502', 'wild_hero888', 'gray_wolf67', 'happy_sun245',
    'sleepy_bunny933', 'loud_dragon156'
]

matches = Match.objects.filter(match_day_time__range=[timezone.now(), timezone.now()+timedelta(days=7)])

predictions = list(Prediction.objects.all())

users = User.objects.filter(username__in = usernames)
users_dict = {user.username : user for user in users}


class Command(BaseCommand):
    help = 'create like for the random users'

    def handle(self, *args, **options):
        
        if not matches.exists():
            self.stdout.write(self.style.WARNING("No matches found for the next 7 days."))
            return
        
        if not predictions:
            self.stdout.write(self.style.WARNING("No predictions found."))
            return

        with transaction.atomic():
            
            for match in matches:
                for name in usernames:
                    user = users_dict.get(name)
                    if not user:
                        self.stdout.write(self.style.WARNING(f"User {name} doesn't exist."))
                        continue
                    
                    try:
                        like, created = Likes.objects.get_or_create(
                            user = user,
                            defaults = {'prediction': random.choice(predictions)},
                            match=match)
                        if created:
                            self.stdout.write(self.style.SUCCESS(f"User {name} has predicted for {match.home_team_name} vs {match.away_team_name}."))
                        else:
                            self.stdout.write(self.style.SUCCESS(f"User {name} already predicted for {match.home_team_name} vs {match.away_team_name}."))
                    except IntegrityError as e:
                        self.stdout.write(self.style.ERROR(f"Failed to create prediction for '{name}' on {match.home_team_name} vs {match.away_team_name}: {str(e)}"))
                    except Exception as e:
                        self.stdout.write(self.style.WARNING(f"Error processing prediction for '{name}' on {match.home_team_name} vs {match.away_team_name}: {str(e)}"))

