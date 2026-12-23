from newsapp.models import NewsModel
from django.views.generic import ListView, DetailView, DeleteView, CreateView, UpdateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin

class NewsListView(ListView):
    model = NewsModel
    template_name = "index.html"
    context_object_name = 'list_news'

    def get_queryset(self):
        category = self.request.GET.get('category')
        if category:
            return NewsModel.objects.filter(category=category)
        return NewsModel.objects.all()

class NewsDetailView(DetailView):
    model = NewsModel
    template_name = "detail.html"
    context_object_name = 'detail_news'

class NewsDelete(LoginRequiredMixin, DeleteView):
    model = NewsModel
    template_name = 'delete.html'
    context_object_name = 'delete'
    success_url = reverse_lazy('list')

class NewsCreate(LoginRequiredMixin, CreateView):
    model = NewsModel
    fields = ['title', 'body', 'image', 'category']
    template_name = 'create.html'
    success_url = reverse_lazy('list')

class NewsUpdate(LoginRequiredMixin, UpdateView):
    model = NewsModel
    fields = ['title', 'body', 'image', 'category']
    template_name = 'create.html'
    success_url = reverse_lazy('list')