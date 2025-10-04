from rest_framework import serializers
from .models import Book,Author,Answer,Question,Tag,UserResponse,ReadingStatus,Review
from django.db.models import Avg
from django.contrib.auth.models import User


class BookListSerializer(serializers.ModelSerializer):
   
    
    class Meta:
        model = Book
        fields = ['title','cover_image']


class ReviewSerializer(serializers.ModelSerializer):

   

    class Meta:
        model = Review
        fields = ['review_text','rating']


class BookDetailSerializer(serializers.ModelSerializer):

    average_rating = serializers.FloatField(read_only=True)
    reviews = ReviewSerializer(many=True,read_only=True)
    class Meta:
        model = Book
     
        fields = [
            'id', 
            'title', 
            'author', 
            'description',
            
            'publication_date',
            
            'average_rating', 
            'reviews'        
        ]

    
       
    

class AuthorSerializer(serializers.ModelSerializer):

    class Meta:
        model = Author
        fields = '__all__'


class AnswerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Answer
        fields = ['id','text']

class QuestionsSerializer(serializers.ModelSerializer):
    
    answers = AnswerSerializer(many=True,read_only=True)
    class Meta:
        model = Question
        fields = ['id','text','answers']


class UserResponseSerializer(serializers.ModelSerializer):

    class Meta:
        model = UserResponse
        fields = ['answer','question']




class TagSerializer(serializers.ModelSerializer):

    class Meta:
        model = Tag
        fields = '__all__'

    

class ReadingStatusSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReadingStatus
        fields = ['status','book']



class UserSerializer(serializers.ModelSerializer):
    
    class Meta:

        model = User
        fields = ['username','password','password','email']

        extra_kwargs = {
            'password': {'write_only': True}
        }



        def create(self,validated_data):

            password = validated_data.pop('password',None)
            instanse = self.Meta.model(**validated_data)

            if password is not None:
                instanse.set_password(password)

            instanse.save()
            return instanse
        