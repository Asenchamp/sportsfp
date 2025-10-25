from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.views import View
from .models import Country,League,Match,Likes,Prediction,Sport, Userpreferences
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.views.generic.edit import CreateView
from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic.list import ListView
from django.urls import reverse_lazy
from .forms import CustomUserCreationForm
from django.core.cache import cache
from django.views.decorators.csrf import csrf_exempt
import pytz
from django.utils import timezone
import random
from django.db.models import Case, When, Value, IntegerField
from django.contrib.auth.models import AnonymousUser
from datetime import datetime, timedelta
import pytz
from django.core.paginator import Paginator
# Create your views here.

class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'register.html'
    success_url = reverse_lazy('login')

class CustomLoginView(LoginView):
    template_name = 'login.html'
    redirect_authenticated_user = True
    authentication_form = None

    def get_success_url(self):
        return reverse_lazy('landing')
    
class CustomLogoutView(LogoutView):
    template_name = 'logout.html'
    next_page = reverse_lazy('landing')
    

def about(request):
    return render(request, 'about.html')

class landingPage(View):
    template_name = 'landing.html'

    def get(self, request, sport = None, match_slug = None):
        return self.handle_request(request)
    
    def post(self, request):
        return self.handle_request(request)
    
    def handle_request(self, request, sport = None, match_slug = None):
        data = request.POST if request.method == 'POST' else request.GET

        sport_filter = data.get('sport_filter', '') or self.kwargs.get('sport', '')
        country_filter = data.get('country_filter', '')
        league_filter = data.get('league_filter', '')
        match_slug = self.kwargs.get('match_slug', '')
        
        #get the users default sport
        try: 
            if isinstance(request.user, AnonymousUser):
                default_sport = None
            else:
                user_pref = Userpreferences.objects.get(user = request.user)
                default_sport = user_pref.default_sport
                # print('Default sport: ', default_sport)
        except Userpreferences.DoesNotExist:
            default_sport = None
            # print('Default sport: ', default_sport)

        week_ago = timezone.now() - timedelta(days=17)
        week_next = timezone.now() + timedelta(days=7)
        match = Match.objects.filter(match_day_time__range = [week_ago,week_next])
        # match = Match.objects.all()
        #prioritise matches from the users default sport
        # if default_sport:
        #     match = match.select_related('league_name__sport_name').annotate(
        #         is_default_sport = Case(
        #             When(league_name__sport_name = default_sport, then = Value(0)),
        #             default = Value(1),
        #             output_field = IntegerField()
        #         )
        #     ).order_by('is_default_sport', '-match_day_time')
        #     # print('Sorted by default sport')
        # else:
        #     match = match.select_related('league_name__sport_name').order_by('-match_day_time')

        # if default_sport:
        #     match = match.select_related('league_name__sport_name').annotate(
        #         is_default_sport=Case(
        #             When(league_name__sport_name=default_sport, then=Value(0)),
        #             default=Value(1),
        #             output_field=IntegerField()
        #         ),
        #         time_sort_key=Case(
        #             When(match_day_time__gt=timezone.now(), then=Value(0)),  # Future: key 0 (comes first within group)
        #             default=Value(1),  # Past/Current: key 1 (comes last within group)
        #             output_field=IntegerField()
        #         )
        #     ).order_by('is_default_sport', 'time_sort_key', 'match_day_time')  # Sport first, then time priority, then ascending date
        #     # print('Sorted by default sport')
        # else:
        #     match = match.select_related('league_name__sport_name').annotate(
        #         time_sort_key=Case(
        #             When(match_day_time__gt=timezone.now(), then=Value(0)),  # Future: key 0 (comes first)
        #             default=Value(1),  # Past/Current: key 1 (comes last)
        #             output_field=IntegerField()
        #         )
        #     ).order_by('time_sort_key', 'match_day_time')  # Time priority, then ascending date

        # matches = cache.get('all_matches')
        # if matches is None:
        #     matches = match
        #     cache.set('all_matches', matches, 0)


        now = timezone.now()  # For the future/past check
        if default_sport:
            match = match.select_related('league_name__sport_name').annotate(
                is_default_sport=Case(
                    When(league_name__sport_name=default_sport, then=Value(0)),
                    default=Value(1),
                    output_field=IntegerField()
                ),
                time_sort_key=Case(
                    When(match_day_time__gt=now, then=Value(0)),  # Future: key 0 (comes first)
                    default=Value(1),  # Past/Current: key 1 (comes last)
                    output_field=IntegerField()
                )
            ).order_by('is_default_sport', 'time_sort_key', 'match_day_time')  # Sport first, then time priority, then ascending date
            # print('Sorted by default sport')
        else:
            match = match.select_related('league_name__sport_name').annotate(
                time_sort_key=Case(
                    When(match_day_time__gt=now, then=Value(0)),  # Future: key 0 (comes first)
                    default=Value(1),  # Past/Current: key 1 (comes last)
                    output_field=IntegerField()
                )
            ).order_by('time_sort_key', 'match_day_time')  # Time priority, then ascending date

        matches = cache.get('all_matches')
        if matches is None:
            # matches = match.order_by('match_day_time')
            matches = match
            cache.set('all_matches', matches, 0)

        predictions = cache.get('all_predictions')
        if predictions is None:
            predictions = Prediction.objects.all()
            cache.set('all_predictions', predictions, 0)

        sports = cache.get('all_sports')
        if sports is None:
            sports = Sport.objects.all()
            cache.set('all_sports', sports, 0)

        countries = cache.get('all_countries')
        if countries is None:
            countries = Country.objects.all()
            cache.set('all_countries', countries, 0)

        leagues = cache.get('all_leagues')
        if leagues is None:
            leagues = League.objects.all()
            cache.set('all_leagues', leagues, 0)
    
        if league_filter:
            matches = matches.filter(league_name__league_name = league_filter)
        if sport_filter:
            matches = matches.filter(league_name__sport_name__sport_name = sport_filter)
        if country_filter:
            matches = matches.filter(league_name__country_name__country_name = country_filter)
        if match_slug:
            matches = matches.filter(match_slug=match_slug)
       
        # Get user time zone from the session
        timezone_str = request.session.get('user_timezone', 'UTC')
        try:
            user_tz = pytz.timezone(timezone_str)
            # print('User TimeZone: ', user_tz)
        except pytz.exceptions.UnknownTimeZoneError:
            user_tz = pytz.UTC
            # print('Fallback TimeZone: ', user_tz)

        # Convert match times to user time zone
        for match in matches:
            if match.match_day_time:  
                utc_time = match.match_day_time
                if timezone.is_naive(utc_time):  
                    utc_time = timezone.make_aware(utc_time, pytz.UTC)
                local_time = utc_time.astimezone(user_tz)

                match.match_day_time_local  = local_time.strftime('%B %d, %Y %H:%M')
            # print('Time: ', match.match_day_time_local)

        # count likes
        likes_count = {}
        for m in matches:
            likes_count[m.id]={
                p.id: Likes.objects.filter(match = m, prediction=p).count()
                for p in predictions
            }
        
        # Get user's current likes (if authenticated)
        user_likes = {}
        if request.user.is_authenticated:
            user_likes = {
                like.match_id: like.prediction_id
                for like in Likes.objects.filter(user=request.user).select_related('match', 'prediction')
            }
        # print(likes_count)
        context = {
            'matches': matches,
            'predictions':predictions,
            'sports':sports,
            'countries':countries,
            'leagues':leagues,
            'likes_count':likes_count,
            'user_likes':user_likes,
            'user_timezone': timezone_str,
            'match_slug': match_slug, 
            'sport_filter': sport_filter,
            }

        paginator = Paginator(matches, 9)
        page_number = request.GET.get('page') or request.POST.get('page')
        page_obj = paginator.get_page(page_number)
        context['page_obj'] = page_obj
        return render(request, self.template_name, context)
        
class likeView(LoginRequiredMixin, View):

    def post(self, request, match_id, prediction_id):
        match = get_object_or_404(Match, id=match_id)
        prediction = get_object_or_404(Prediction, id=prediction_id)
        user = request.user

        now = datetime.now()
        now_str = now.strftime("%Y-%m-%d %H:%M:%S")
        now_utc = pytz.utc.localize(now)

        print(f"Current date:  {now_utc}")
        print(f"Match date:  {match.match_day_time}")

        time_difference = now_utc - match.match_day_time

        print(f"Difference in secs: {time_difference.total_seconds()}")

        if time_difference.total_seconds() >= 1800:

            action = 'predictions closed '
            likes_count = {
                str(p.id): Likes.objects.filter(match=match, prediction=p).count() 
                for p in Prediction.objects.all()
            }

            print(likes_count)
            return JsonResponse({
                'likes_count':likes_count,
                'success':False,
                'action':action
                })
        else:

            existing_like = Likes.objects.filter(user=user, match=match).first()

            if existing_like:
                if existing_like.prediction == prediction:
                    existing_like.delete() #remove prediction
                    action = 'unliked'
                else:
                    existing_like.prediction = prediction
                    existing_like.save() # add prediction
                    action = 'switched'
            else:
                Likes.objects.create(user = user, prediction = prediction, match = match)
                action = 'liked'


            # likes_count = {}
            # for p in Prediction.objects.all():
            #     likes_count[p.id] = Likes.objects.filter(match = match, prediction = prediction). count()
            likes_count = {
                str(p.id): Likes.objects.filter(match=match, prediction=p).count() 
                for p in Prediction.objects.all()
            }

            print(likes_count)
            return JsonResponse({
                'likes_count':likes_count,
                'success':True,
                'action':action
                })


@csrf_exempt
def set_timezone(request):
    if request.method == 'POST':
        import json
        data = json.loads(request.body)
        timezone_str = data.get('timezone', 'UTC')
        try:
            pytz.timezone(timezone_str)  # Validate
            request.session['user_timezone'] = timezone_str
            return JsonResponse({'status': 'success'})
        except pytz.exceptions.UnknownTimeZoneError:
            return JsonResponse({'status': 'error', 'message': 'Invalid timezone'}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Invalid request'}, status=400)



