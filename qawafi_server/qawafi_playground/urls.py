from django.urls import path

from .views import AnalyzerStatusView, PlaygroundView

app_name = "qawafi_playground"

urlpatterns = [
    path("", PlaygroundView.as_view(), name="index"),
    path("status/", AnalyzerStatusView.as_view(), name="status"),
]
