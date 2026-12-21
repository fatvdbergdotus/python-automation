from django.forms import ModelForm, forms

from todo.models import Todo


class TodoForm(ModelForm):
    class Meta:
        model = Todo
        fields = ['title', 'description', 'important']