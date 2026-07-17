from django.contrib import admin
from .models import Todo, Person

admin.site.register(Person)


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ('title', 'done', 'deadline', 'priority')
    search_fields = ('title',)
    list_filter = ('priority', 'deadline')
