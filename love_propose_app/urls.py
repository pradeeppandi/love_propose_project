from django.urls import path
from . import views

urlpatterns = [
    path('', views.lock_screen, name='lock'),
    path('unlock/', views.unlock_heart, name='unlock'),
    path('bts/', views.bts_page, name='bts'),
    path('jin/', views.jin_page, name='jin'),
    path('strength/', views.strength_page, name='strength'),
    path('proposal/', views.proposal_page, name='proposal'),


]
