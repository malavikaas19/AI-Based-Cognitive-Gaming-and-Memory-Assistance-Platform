
from django.contrib import admin
from .models import GamePerformance


@admin.register(GamePerformance)
class GamePerformanceAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'game_name',
        'score',
        'accuracy',
        'difficulty',
        'played_at'
    )

    list_filter = ('difficulty', 'played_at')

    search_fields = ('user__username', 'game_name')
