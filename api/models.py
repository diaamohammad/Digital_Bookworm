from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Author(models.Model):
    name = models.CharField(max_length=100)
    birth_date = models.DateField(null=True, blank=True) 
    bio = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name
    


class Tag(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    


class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    description = models.TextField() 
    tag = models.ManyToManyField(Tag,blank= True)
    publication_date = models.DateField(null=True, blank=True)
   
    cover_image = models.ImageField(upload_to="books/covers/", null=True, blank=True)
   
    book_file = models.FileField(upload_to="books/files/", null=True, blank=True)

    def __str__(self):
        return self.title
    

    
class Question(models.Model):
    text = models.CharField(max_length=200,unique=True)



class Answer(models.Model):
    text = models.TextField()
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE)
    question = models.ForeignKey(Question,on_delete=models.CASCADE,related_name='answers') 
    



class UserResponse(models.Model):

    answer = models.ForeignKey(Answer,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    question = models.ForeignKey(Question,on_delete=models.CASCADE)

    class Meta:
        unique_together = ['user','question'] 

class ReadingStatus(models.Model):
   
    class Status(models.TextChoices):
        WANT_TO_READ = 'WTR', 'Want to Read'
        READING = 'READING', 'Currently Reading'
        READ = 'READ', 'Read'

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.WANT_TO_READ)

    class Meta:
        
        constraints = [
            models.UniqueConstraint(fields=['user', 'book'], name='unique_reading_status')
        ]

    def __str__(self):
        return f'{self.user.username} - {self.book.title} ({self.get_status_display()})'

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reviews')
    review_text = models.TextField()
   
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
       
        constraints = [
            models.UniqueConstraint(fields=['user', 'book'], name='unique_review')
        ]

    def __str__(self):
        return f'Review by {self.user.username} for {self.book.title}'
    

