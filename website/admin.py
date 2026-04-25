from django.contrib import admin
from website.models import Contact

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    date_hierarchy = 'created_date'
    # empty_value_display = '-empty-'
    empty_value_display = 'null'
    fields = ('name',)
    list_display = ('name', 'email', 'created_date')
    list_filter = ('email',)
    search_fields = ['name','email']
    # ordering = ['-created_date']
    # ordering = ['-created_date']

# admin.site.register(Contact, ContactAdmin)
