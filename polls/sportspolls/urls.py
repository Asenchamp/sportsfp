# from django.urls import path
# from . import views
# from django.contrib.sitemaps.views import sitemap
# from .sitemaps import sitemaps

# urlpatterns =[
#     path('', views.landingPage.as_view(), name='landing'),
#     path('like/<int:match_id>/<int:prediction_id>/', views.likeView.as_view(), name='like'),
#     path('signup/', views.RegisterView.as_view(), name='signup'),
#     path('login/', views.CustomLoginView.as_view(), name='login'),
#     path('logout/', views.CustomLogoutView.as_view(), name='logout'),
#     path('set-timezone/', views.set_timezone, name='set_timezone'),
#     path('<str:sport>/<str:match_slug>/', views.landingPage.as_view(), name='landing'),
#     path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
# ]
from django.urls import path
from . import views
from .sitemaps import sitemaps
from django.http import HttpResponse
from django.contrib.sitemaps import Sitemap
from django.utils import timezone

def sitemap_xml(request):
    # Initialize the XML structure
    xml = ['<?xml version="1.0" encoding="UTF-8"?>']
    xml.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">')

    # Iterate through all sitemaps defined in sitemaps dict
    for sitemap_name, sitemap_class in sitemaps.items():
        sitemap = sitemap_class()
        for item in sitemap.items():
            # Get the URL location
            loc = sitemap.location(item)
            # Ensure the URL is fully qualified (add domain if needed)
            if not loc.startswith('http'):
                loc = request.build_absolute_uri(loc)
            # Start URL entry
            xml.append('<url>')
            xml.append(f'<loc>{loc}</loc>')
            # Add changefreq and priority
            xml.append(f'<changefreq>{sitemap.changefreq}</changefreq>')
            xml.append(f'<priority>{sitemap.priority}</priority>')
            # Add lastmod if available
            if hasattr(sitemap, 'lastmod') and sitemap.lastmod(item):
                lastmod = sitemap.lastmod(item).strftime('%Y-%m-%d')
                xml.append(f'<lastmod>{lastmod}</lastmod>')
            xml.append('</url>')

    xml.append('</urlset>')
    # Join the XML lines and return as HttpResponse
    return HttpResponse('\n'.join(xml), content_type='application/xml')

urlpatterns = [
    path('', views.landingPage.as_view(), name='landing'),
    path('about/', views.about, name='about'),
    path('like/<int:match_id>/<int:prediction_id>/', views.likeView.as_view(), name='like'),
    path('signup/', views.RegisterView.as_view(), name='signup'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('set-timezone/', views.set_timezone, name='set_timezone'),
    path('<str:sport>/<str:match_slug>/', views.landingPage.as_view(), name='landing'),
    path('sitemap.xml', sitemap_xml, name='sitemap'),
]