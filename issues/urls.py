from django.urls import path
from .views import IssueListCreateView, ReporterListCreateView

urlpatterns = [
    path('issues/', IssueListCreateView.as_view(), name='issue-list'),
    path('reporters/', ReporterListCreateView.as_view(), name='reporter-list'),
]