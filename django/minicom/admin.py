from django.contrib import admin
from .models import User, Message, Issue

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'email')
    search_fields = ('email',)
    readonly_fields = ('id',)

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'to_user', 'message', 'is_read')
    list_filter = ('is_read',)
    search_fields = ('to_user__email', 'message')
    readonly_fields = ('id',)

@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'issue_summary', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('user__email', 'issue_summary', 'conversation_summary')
    readonly_fields = ('id', 'created_at')