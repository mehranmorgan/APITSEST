from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView

from article.models import Article
from article.serializers import ArticleSerializer


# Create your views here.
class ArticleList(APIView):
    serializer_class = ArticleSerializer
    def get(self, request):
        articles = Article.objects.all()
        serializer = ArticleSerializer(articles, many=True)
        return Response(serializer.data)
