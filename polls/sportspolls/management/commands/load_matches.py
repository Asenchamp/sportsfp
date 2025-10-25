import json
from django.core.management.base import BaseCommand
from sportspolls.models import Match, League
from datetime import datetime
from django.core.exceptions import ObjectDoesNotExist
from django.db import transaction

class Command(BaseCommand):
    help = 'load matches from JSON files'

    def add_arguments(self, parser):
        parser.add_argument(
            '--file',
            type = str,
            help = 'Path to the JSON file containing match data'
        )
        parser.add_argument(
            '--league',
            type = str,
            help = 'Name of the league (e.g "Laliga")',
            required = True
        )

    def load_json(self, filename):
        try:
            with open (filename, "r", encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            self.stdout.write(self.style.ERROR(f"File {filename} not found"))
            return []
        except json.JSONDecodeError:
            self.stdout.write(self.style.ERROR(f"Invalid JSON format in {filename}"))
            return []
        
    def parse_date(self, date_str):
        """Parse date string in format 'DD.MM. HH:MM' to a datetime object"""
        try:
            month = int(date_str.split('.')[1])            
            current_year = 2025 if month >= 9 else 2026
            return datetime.strptime(f"{date_str} {current_year}", "%d.%m. %H:%M %Y")
        except ValueError as e:
            self.stdout.write(self.style.WARNING(f"Invalid data format: {date_str}. Error: {e}"))
            return None

        
    def handle(self, *args, **options):
        filename = options['file']
        league_name = options['league']
        try:
            league = League.objects.get(league_name = league_name)
        except ObjectDoesNotExist:
            self.stdout.write(self.style.ERROR(f"League '{league_name}' does not exist"))
            return
        

        data = self.load_json(filename)
        if not data:
            self.stdout.write(self.style.ERROR("No data to process"))
            return
        
        try:
            with transaction.atomic():
                for match in data:
                    try:
                        match_time = self.parse_date(match["match_day_time"])
                        if not match_time:
                            raise ValueError(f"Invalid date for match: {match.get('home_team_name', 'Unknown')} vs {match.get('away_team_name', 'Unknown')}")

                        Match.objects.get_or_create(
                            home_team_name = match["home_team_name"],
                            away_team_name = match["away_team_name"],
                            league_name = league,
                            match_day_time = match_time,
                            defaults={
                                'home_team_score': None,
                                'away_team_score': None
                            }
                        )
                        self.stdout.write(self.style.SUCCESS(
                            f'Added/Uploaded: {match["home_team_name"]} vs {match["away_team_name"]} at {match_time}'
                        ))
                    except KeyError as e:
                        self.stdout.write(self.style.WARNING(f"Missing key in match data: {e}"))
                    except Exception as e:
                        self.stdout.write(self.style.WARNING(f"Error processing match {match.get('home_team_name', 'Unknown')}"
                                                            f"Error processing match {match.get('away_team_name', 'Unknown')} : {e}"))
                        self.stdout.write(self.style.SUCCESS(f"Finished loading {league_name} matches from {filename}"))
        except ValueError as e:
            self.stdout.write(self.style.ERROR(f"Transaction failed for {league_name} matches from {filename}"))
            return











