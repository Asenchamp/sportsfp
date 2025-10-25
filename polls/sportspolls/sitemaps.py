from django.contrib.sitemaps import Sitemap
from .models import Match

class MatchSitemap(Sitemap):
    changefreq = "daily"
    priority = 0.9

    def items(self):
        # Add ordering to ensure consistent results
        return Match.objects.all().order_by('id')  # Or another field like 'match_date' or 'created_at'

    def location(self, item):
        return f'/{item.league_name.sport_name.sport_name}/{item.match_slug}/'

sitemaps = {
    'matches': MatchSitemap,
}