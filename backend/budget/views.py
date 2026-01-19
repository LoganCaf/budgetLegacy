from django.views.generic import ListView, UpdateView, CreateView, DeleteView
from .models import category, transaction, bank
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.conf import settings



class categoryListView(LoginRequiredMixin, ListView):
    login_url = '/login/'
    def get_queryset(self):
        return category.objects.filter(user=self.request.user)
class categoryCreateView(LoginRequiredMixin, CreateView):
    login_url = '/login/'
    model = category
    fields = ['name', 'planned']
    success_url = '/'
    def form_valid(self, form):
        form.instance.spent = 0.00
        form.instance.remaining = form.instance.planned
        form.instance.user = self.request.user
        return super().form_valid(form)
class categoryUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    login_url = '/login/'
    model = category
    fields = ['name', 'planned']
    success_url = '/'
    def test_func(self):
        cat = self.get_object()
        if self.request.user == cat.user:
            return True
        return False
class categoryDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    login_url = '/login/'
    model = category
    success_url = '/'
    def test_func(self):
        cat = self.get_object()
        if self.request.user == cat.user:
            return True
        return False
class transactionListView(LoginRequiredMixin, ListView):
    login_url = '/login/'
    def get_queryset(self):
        return transaction.objects.filter(cat__in=self.request.user.category_set.all())
class transactionCreateView(LoginRequiredMixin, CreateView):
    login_url = '/login/'
    model = transaction
    fields = ['amount', 'date', 'fromBank', 'cat']
    success_url = '/'
    def form_valid(self, form):
        form.instance.business = self.request.user.username
        form.instance.fromBank = self.request.user.bank_set.filter(name=self.request.user.username).first() 
        if self.request.user == form.instance.fromBank.user and self.request.user == form.instance.cat.user:
            return super().form_valid(form)
        return super().form_invalid(form)
class transactionUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    login_url = '/login/'
    model = transaction
    fields = ['business', 'amount', 'date', 'fromBank', 'cat']
    success_url = '/'
    def test_func(self):
        trans = self.get_object()
        if self.request.user == trans.fromBank.user and self.request.user == trans.cat.user and self.request.user.username == trans.business:
            return True
        return False
class transactionDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    login_url = '/login/'
    model = transaction
    success_url = '/'
    def test_func(self):
        trans = self.get_object()
        if self.request.user == trans.fromBank.user and self.request.user == trans.cat.user and self.request.user.username == trans.business:
            return True
        return False
class bankListView(LoginRequiredMixin, ListView):
    login_url = '/login/'
    def get_queryset(self):
        return bank.objects.filter(user=self.request.user)
class bankCreateView(LoginRequiredMixin, CreateView):
    login_url = '/login/'
    model = bank
    fields = ['name', 'balance']
    success_url = '/'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["plaid_api_base_url"] = getattr(settings, "PLAID_API_BASE_URL", "http://localhost:8080")
        return context
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
class bankDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    login_url = '/login/'
    model = bank
    success_url = '/'
    def test_func(self):
        bnk = self.get_object()
        if self.request.user == bnk.user and bnk.fromBank.name != self.request.user.username:
            return True
        return False
