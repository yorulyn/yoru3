from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.auth import get_user_model
from .models import Portfolio, Template

User = get_user_model()

from django.urls import reverse_lazy
class HomePageView(TemplateView):
    template_name = 'app/home.html'

class AboutPageView(TemplateView):
    template_name = 'app/about.html'

class PortfolioListView(ListView):
    model = Portfolio
    context_object_name = 'portfolios'
    template_name = 'app/portfolio_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.get('q', '')
        if query:
            filtered_porfolios = Portfolio.objects.filter(title__icontains=query).order_by('-created_at')
        else:
            filtered_porfolios = Portfolio.objects.all().order_by('-created_at')
        context['portfolios'] = filtered_porfolios
        context['total_portfolios'] = Portfolio.objects.count()
        context['total_templates'] = Template.objects.count()
        context['total_users'] = User.objects.count()
        return context

class PortfolioDetailView(DetailView):
    model = Portfolio
    context_object_name = 'portfolio'
    template_name = 'app/portfolio_detail.html'

class PortfolioCreateView(CreateView):
    model = Portfolio
    fields = ['title', 'user', 'bio', 'template']
    template_name = 'app/portfolio_create.html'
    success_url = reverse_lazy('portfolio')


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['users'] = User.objects.all()
        return context

class PortfolioUpdateView(UpdateView):
    model = Portfolio
    fields = ['title', 'user', 'bio', 'template']
    template_name = 'app/portfolio_update.html'
    success_url = reverse_lazy('portfolio')

class PortfolioDeleteView(DeleteView):
    model = Portfolio
    template_name = 'app/portfolio_delete.html'
    success_url = reverse_lazy('portfolio')