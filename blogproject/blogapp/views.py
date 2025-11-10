from django.shortcuts import render
from django.views.generic import ListView,DetailView
from .models import BlogPost
from django.views.generic import FormView
from django.urls import reverse_lazy
from .forms import ContactForm
from django.contrib import messages
from django.core.mail import EmailMessage


# Create your views here.
class IndexView(ListView):
    template_name = 'blogapp/index.html'
    context_object_name = 'orderby_records'
    queryset = BlogPost.objects.order_by('-posted_at')
    paginate_by = 4

class BlogDetail(DetailView):
    template_name = 'blogapp/post.html'
    model = BlogPost
    
class ScienceView(ListView):
    template_name = 'blogapp/science_list.html'
    model = BlogPost
    context_object_name = 'science_records'
    queryset = BlogPost.objects.filter(category = 'science').order_by('-posted_at')
    paginate_by = 2

class DailylifeView(ListView):
    template_name = 'blogapp/dailylife_list.html'
    model = BlogPost
    context_object_name = 'dailylife_records'
    queryset = BlogPost.objects.filter(category = 'dailylife').order_by('-posted_at')
    paginate_by = 2

class MusicView(ListView):
    template_name = 'blogapp/music_list.html'
    model = BlogPost
    context_object_name = 'music_records'
    queryset = BlogPost.objects.filter(category = 'music').order_by('-posted_at')
    paginate_by = 2

class ContactView(FormView):
    template_name ='contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('blogapp:contact')
      
    def form_valid(self, form):
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        title = form.cleaned_data['title']
        message = form.cleaned_data['message']
        subject = 'お問い合わせ: {}'.format(title)
        message = \
          '送信者名: {0}\nメールアドレス: {1}\n タイトル:{2}\n メッセージ:\n{3}' \
          .format(name, email, title, message)
        from_email = 'xxx@gmail.com'
        to_list = ['xxx@gmail.com']
        message = EmailMessage(subject=subject,
                               body=message,
                               from_email=from_email,
                               to=to_list,)
        messages.success(self.request, 'お問い合わせは正常に送信されました。')
        return super().form_valid(form)
