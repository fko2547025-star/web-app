from django.urls import path
from . import views

app_name = 'seisaku'

urlpatterns = [
    path('',views.TopView.as_view(),name='top'),
    #path('blog-detail/<int:pk>/',views.BlogDetail.as_view(),name='blog_detail'),
    ]