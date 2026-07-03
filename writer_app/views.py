from django.shortcuts import render
from django.views import generic

from writer_app.models import Text

# Create your views here.
class TextsListView(generic.ListView):
    model = Text
    paginate_by = 10
    template_name = "writer_app/text_list.html"

class TextDetailView(generic.DetailView):
    model = Text
    context_object_name = "text"
    template_name = "writer_app/text_detail.html"

class WritingWindowView(generic.CreateView):
    model = Text
    template_name = "writer_app/writing_window.html"
    fields = ["title", "text"]
    success_url = "/"

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields["title"].required = False
        return form


class TextEditView(generic.UpdateView):
    model = Text
    template_name = "writer_app/writing_window.html"
    fields = ["title", "text"]
    success_url = "/"

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields["title"].required = False
        return form