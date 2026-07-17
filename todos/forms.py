from django import forms
from .models import Person
from .models import Todo


class UserForm(forms.Form):
    name = forms.CharField(max_length=100, required=True, label="Your name")
    age = forms.CharField(max_length=3, required=True, label='Your age')
    job = forms.CharField(max_length=100, required=False, label='Your job')


class TodoForm(forms.ModelForm):

    class Meta:
        model = Todo
        fields = ['title', 'description', 'done',
                  'deadline', 'priority', 'owner']
        widgets = {
                'deadline': forms.DateInput(attrs={'type': 'date'})
                }


class PersonForm(forms.ModelForm):

    class Meta:
        model = Person
        fields = ['name', 'job', 'birthdate']
        widgets = {
                'birthdate': forms.DateInput(attrs={'type': 'date'})
                }
