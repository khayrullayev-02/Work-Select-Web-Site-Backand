from django.contrib import admin
from .models import Test, Question, AnswerOption, UserTestResult

@admin.register(Test)
class TestAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at')
    search_fields = ('name',)

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text', 'test')
    search_fields = ('text',)
    list_filter = ('test',)

@admin.register(AnswerOption)
class AnswerOptionAdmin(admin.ModelAdmin):
    list_display = ('text', 'question', 'score', 'career')
    search_fields = ('text',)
    list_filter = ('question',)

@admin.register(UserTestResult)
class UserTestResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'test', 'total_score', 'suggested_career', 'taken_at')
    list_filter = ('test', 'suggested_career')
