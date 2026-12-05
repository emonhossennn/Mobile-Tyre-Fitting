from django.contrib import admin
from .models import Service,Area,Post,Review,Business
@admin.register(Service,Area,Post)
class ContentAdmin(admin.ModelAdmin):
    list_display=('title','published','order'); list_editable=('published','order'); prepopulated_fields={'slug':('title',)}; search_fields=('title','summary','body')
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display=('name','published','order'); list_editable=('published','order')
@admin.register(Business)
class BusinessAdmin(admin.ModelAdmin):
    def has_add_permission(self,request): return not Business.objects.exists() and super().has_add_permission(request)
admin.site.site_header='Tee4Tyre website management'
