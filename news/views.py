from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
#from news.models import Source, Article
from news.serializers import SourceSerializer, ArticleSerializer


def project_home(request):
    return render(request, 'home.html')

def update_profile(request, user_id):
    user = User.objects.get(pk=user_id)
    user.profile.extra_Field_1 = 'Lorem ipsum dolor sit amet, consectetur adipisicing elit...'
    user.save()
"""
def view_article(request):
    #all_hits_by_specific_user = Hitcount.objects.filter(article=somearticle, user=someuser).first().hits

    #total_unique_hits = HitCount.objects.count()
    return render(request, 'single-article.html')

#API VIEWS
@api_view(["GET"])
def hello_world(request):
    return Response({"message: hello world"})

@api_view(["GET"])
def sources(request): 
    quaryset = Source.objects.all()
    serialized = SourceSerializer(quaryset, many=True)
    return Response(serialized.data)

@api_view(["GET"])
def articles(request):
    quaryset = Article.objects.all()
    serialized =ArticleSerializer(quaryset, many=True)
    return Response(serialized.data)
    """