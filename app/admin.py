from django.contrib import admin
from .models import News, Category
from django.utils.html import format_html


admin.site.register(Category)


@admin.register(News)
class NewsAdmin(admin.ModelAdmin): 
    list_display = ('title', 'image_tag')
    search_fields = ('title', 'author')
    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" />', obj.image.url)
        return "No Image"
    image_tag.short_description = 'Image'
