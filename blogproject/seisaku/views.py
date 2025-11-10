from django.shortcuts import render
from django.views.generic.base import TemplateView
#from .models import BlogPost


# Create your views here.
class TopView(TemplateView):
    template_name = 'seisaku/top.html'
    #queryset = BlogPost.objects.order_by('-posted_at')

