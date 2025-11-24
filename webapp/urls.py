from django.contrib import admin
from django.urls import path
from webapp.views import (ArticleView, ArticleDetailView, ArticleCreateView,
                          ArticleUpdateView, ArticleDeleteView,
                          CommentCreateView, CommentUpdateView, CommentDeleteView,)

app_name = 'webapp'
urlpatterns =[
    path('', ArticleView.as_view(), name='article_list'),
    path('article/<int:pk>', ArticleDetailView.as_view(), name='article_detail'),
    path('article/create/', ArticleCreateView.as_view(), name='article_create'),
    path('article/<int:pk>/update/', ArticleUpdateView.as_view(), name='article_update'),
    path('article/<int:pk>/delete/', ArticleDeleteView.as_view(), name='article_delete'),
    path('article/<int:pk>create/', CommentCreateView.as_view(), name='comment_create'),
    path('comment/<int:pk>update/', CommentUpdateView.as_view(), name='comment_update'),

    path('comment/<int:pk>delete/', CommentDeleteView.as_view(), name='comment_delete'),
]