from django.urls import path
from .views import GenerateBriefingView

urlpatterns = [
    path('generate/', GenerateBriefingView.as_view(), name='generate-briefing'),
]
