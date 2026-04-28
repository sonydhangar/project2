from django.contrib import admin
from .models import Contact

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email')
    search_fields = ('name', 'email', 'message')
    readonly_fields = ('name', 'email', 'message')

    def has_add_permission(self, request):
        return False
from .models import CategorySection

admin.site.register(CategorySection)
from .models import Category

admin.site.register(Category)