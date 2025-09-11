from rest_framework.urls import path
from . import views
from rest_framework.authtoken.views import obtain_auth_token

app_name = 'article'

urlpatterns = [
    path('', views.ArticleList.as_view(), name='article-list'),
    path('api-token-auth/', obtain_auth_token)
]

