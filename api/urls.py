from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    BookView,
    Authorview,
    ListQuestions,
    QuizResponse,
    Reviewbook,
    MylibrayView
)

router = DefaultRouter()
router.register(r'books', BookView, basename='book')
router.register(r'authors', Authorview, basename='author')

urlpatterns = [
    path('', include(router.urls)),
    path('questions/', ListQuestions.as_view(), name='question-list'),
    path('responses/', QuizResponse.as_view(), name='quiz-response'),

  
    path('mylibrary/', MylibrayView.as_view(), name='my-library-list'),
    
 
    
    path('books/<int:book_pk>/add-to-library/', MylibrayView.as_view(), name='add-to-library'),

    
    path('books/<int:book_pk>/reviews/', Reviewbook.as_view(), name='book-reviews-create'),
]