from django.contrib import admin
from .models import *
# Register your models here.

class ConversationAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'created_at')
    list_filter = ('created_at',)
    ordering = ('-created_at',)

class MessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'conversation', 'sender', 'timestamp')
    list_filter = ('sender', 'timestamp')
    search_fields = ('content',)
    ordering = ('-timestamp',)




admin.site.register(Conversation, ConversationAdmin)
admin.site.register(Message, MessageAdmin)


