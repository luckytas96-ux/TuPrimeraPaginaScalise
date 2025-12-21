from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Page

class PageListView(ListView):
    model = Page
    template_name = "pages/page_list.html"
    context_object_name = "pages"
    ordering = ["-created_at"]

class PageDetailView(DetailView):
    model = Page
    template_name = "pages/page_detail.html"
    context_object_name = "page"
    slug_field = "slug"
    slug_url_kwarg = "slug"

class PageCreateView(LoginRequiredMixin, CreateView):
    model = Page
    fields = ["title", "subtitle", "content", "image"]
    template_name = "pages/page_form.html"
    success_url = reverse_lazy("pages:list")

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class AuthorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        obj = self.get_object()
        return obj.author == self.request.user

class PageUpdateView(LoginRequiredMixin, AuthorRequiredMixin, UpdateView):
    model = Page
    fields = ["title", "subtitle", "content", "image"]
    template_name = "pages/page_form.html"

    def get_success_url(self):
        return reverse_lazy("pages:detail", kwargs={"slug": self.object.slug})

class PageDeleteView(LoginRequiredMixin, AuthorRequiredMixin, DeleteView):
    model = Page
    template_name = "pages/page_confirm_delete.html"
    success_url = reverse_lazy("pages:list")
