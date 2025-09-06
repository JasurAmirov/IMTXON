from django.urls import path
from .views import NotebookListView,NotebookCreateView,NotebookUpdateView,NotebookDeleteView,NotebookDetailView,NotebookMixedView

urlpatterns= [
    path('noutbooklar/', NotebookListView.as_view()),
    path('noutbook/create/',NotebookCreateView.as_view()),
    path("noutbook/update/<int:pk>/", NotebookUpdateView.as_view()),
    path('noutbook/delete/<int:pk>/',NotebookDeleteView.as_view()),
    path("noutbook/detail/<int:pk>/",NotebookDetailView.as_view()),
    path("noutbook/mixed/<int:pk>/",NotebookMixedView.as_view()),
]