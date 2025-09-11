from rest_framework.urls import path
from . import views


app_name = 'article'
urlpatterns = [
    path('', views.ArticleList.as_view(), name='article-list'),
]