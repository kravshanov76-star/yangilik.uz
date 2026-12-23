from datetime import timedelta

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import ListView, DetailView, DeleteView, CreateView, UpdateView

from newsapp.models import NewsModel

class FaqatOzini(UserPassesTestMixin):
    def test_func(self):
        yangilik = self.get_object()
        return yangilik.author == self.request.user or self.request.user.is_staff

class NewsListView(ListView):
    model = NewsModel
    template_name = "index.html"
    context_object_name = 'list_news'

    def get_queryset(self):
        davr = int(self.request.GET.get('davr', 0))
        oxiri = timezone.now() - timedelta(days=14 * davr)
        boshi = oxiri - timedelta(days=14)
        yangiliklar = NewsModel.objects.filter(
            created_at__gte=boshi,
            created_at__lt=oxiri + timedelta(seconds=1),
        )
        category = self.request.GET.get('category')
        if category:
            yangiliklar = yangiliklar.filter(category=category)
        return yangiliklar

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        davr = int(self.request.GET.get('davr', 0))
        context['davr'] = davr
        context['oldingi_davr'] = davr + 1
        context['keyingi_davr'] = davr - 1
        return context

class NewsDetailView(DetailView):
    model = NewsModel
    template_name = "detail.html"
    context_object_name = 'detail_news'

class NewsDelete(LoginRequiredMixin, FaqatOzini, DeleteView):
    model = NewsModel
    template_name = 'delete.html'
    context_object_name = 'delete'
    success_url = reverse_lazy('list')

class NewsCreate(LoginRequiredMixin, CreateView):
    model = NewsModel
    fields = ['title', 'body', 'image', 'category']
    template_name = 'create.html'
    success_url = reverse_lazy('list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class NewsUpdate(LoginRequiredMixin, FaqatOzini, UpdateView):
    model = NewsModel
    fields = ['title', 'body', 'image', 'category']
    template_name = 'create.html'
    success_url = reverse_lazy('list')