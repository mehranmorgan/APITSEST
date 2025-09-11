from rest_framework import serializers
from .models import Article




class ArticleSerializer(serializers.ModelSerializer):
    user=serializers.ReadOnlyField(source='user.username',read_only=True)
    class Meta:
        model = Article
        fields = ('user','title','content')