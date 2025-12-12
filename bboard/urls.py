from django.urls import path

from bboard.views import index, by_rubric, BbCreateView, add, add_and_save

app_name = 'bboard'

urlpatterns = [
    # path('add/', BbCreateView.as_view(), name='add'),
    path('add/', add_and_save, name='add'),

    path('<int:rubric_id>/', by_rubric, name='by_rubric'),
    path('', index, name='index'),
]