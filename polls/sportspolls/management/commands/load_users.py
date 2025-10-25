from django.core.management.base import BaseCommand
from sportspolls.models import Match, League
from django.db import transaction, IntegrityError
from django.contrib.auth.models import User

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

class Command(BaseCommand):
    help = 'create random users'

    def handle(self, *args, **options):
        password = "http://127.0.0.1:8000/signup/"

        with transaction.atomic():
            for name in usernames:
                try:
                    user, created = User.objects.get_or_create(username = name)
                    if created:
                        user.set_password(password)
                        user.save()
                        self.stdout.write(self.style.SUCCESS(f"User: {name} created successfully."))
                    else:
                        self.stdout.write(self.style.SUCCESS(f"User: {name} already exists."))
                except IntegrityError as e:
                    self.stdout.write(self.style.ERROR(f"Failed to create user '{name}': {str(e)}"))
                except Exception as e:
                    self.stdout.write(self.style.WARNING(f"Error processing users"))
                    
