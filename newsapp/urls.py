from django.urls import path
from newsapp.views import NewsListView, NewsDetailView, NewsDelete, NewsCreate, NewsUpdate

urlpatterns = [
    path("", NewsListView.as_view(), name = "list"),
    path('news/<int:pk>/', NewsDetailView.as_view(), name='detail'),
    path('delete/<int:pk>/', NewsDelete.as_view(), name = 'delete'),
    path('create/', NewsCreate.as_view(), name ='create'),
    path('update/<int:pk>/', NewsUpdate.as_view(), name='update')
]
