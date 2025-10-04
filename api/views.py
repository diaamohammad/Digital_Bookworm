from django.shortcuts import render
from rest_framework import generics,viewsets,permissions,status
from .serializers import BookListSerializer,AuthorSerializer,ReviewSerializer,BookDetailSerializer,ReadingStatusSerializer,QuestionsSerializer,UserResponseSerializer,UserSerializer
from .models import Book,Author,Tag,Answer,Question,Review,ReadingStatus,UserResponse
from rest_framework.decorators import action
from django.db.models import Avg
from rest_framework.response import Response
from collections import Counter


class SignView(generics.CreateAPIView):

    serializer_class = UserSerializer



class BookView(viewsets.ModelViewSet):

    queryset = Book.objects.all()
    serializer_class = BookListSerializer

    def get_permissions(self):
       
       if self.action in ['list','retrieve']:
           permission_classes = [permissions.AllowAny]

       elif self.action in ['create','update','destroy','partial_update']:
           permission_classes = [permissions.IsAdminUser]

       else:
        permission_classes = [permissions.IsAdminUser]
       return [permission() for permission in permission_classes]


    def get_queryset(self):
        
        return Book.objects.annotate(
            average_rating=Avg('reviews__rating')
        ).prefetch_related('reviews')

    

    def get_serializer_class(self):
        
        if self.action == 'list':
            return BookListSerializer
        return BookDetailSerializer
    

class Authorview(viewsets.ModelViewSet):

    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

    def get_permissions(self):
        
        if self.action in ['list','retrieve']:
            permission_classes = [permissions.AllowAny]

        elif self.action in ['create','update','destroy','partial_update']:
            permission_classes = [permissions.IsAdminUser]

        else:
            permission_classes=[permissions.IsAdminUser]

        return [permission() for permission in permission_classes]
    
    


class MylibrayView(generics.ListCreateAPIView):

    
    serializer_class = ReadingStatusSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ReadingStatus.objects.filter(user = self.request.user)
        
    def perform_create(self, serializer):

        book_pk = self.kwargs['book_pk']
        book_instanse = Book.objects.get(pk=book_pk)
        
        serializer.save(user=self.request.user,book=book_instanse)


    
class Reviewbook(generics.CreateAPIView):

  
    serializer_class =ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]



    def perform_create(self, serializer):
       
       book_pk = self.kwargs['book_pk']
       book_instance = Book.objects.get(pk=book_pk)

       serializer.save(user = self.request.user,book=book_instance)
        
        

class ListQuestions(generics.ListAPIView):

    queryset = Question.objects.prefetch_related('answers')
    serializer_class = QuestionsSerializer



class QuizResponse(generics.CreateAPIView):

    
    serializer_class = UserResponseSerializer

    
    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data =request.data,many=True)
        serializer.is_valid(raise_exception=True)
        serializer.save(user = self.request.user)
        answers_id = [item['answer'].id for item in serializer.validated_data ]

        answers_with_tags = Answer.objects.filter(id__in=answers_id).select_related('tag')

        tag_list=[answer.tag for answer in answers_with_tags if answer.tag]


        tags_count=Counter(tag_list)
       
        most_common_tag_object = tags_count.most_common(1)[0][0]
        recommend_books = Book.objects.filter(tag=most_common_tag_object)
        book_serializer = BookListSerializer(recommend_books, many=True)

        return Response({
        'message': 'your message was created',
        
        'tag': most_common_tag_object.name, 
        'recommend_books': book_serializer.data
         }, status=status.HTTP_201_CREATED)
        
        
       

        
        
    


    

