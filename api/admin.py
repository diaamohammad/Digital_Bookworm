from django.contrib import admin
from .models import Question,Book,Answer,Author,ReadingStatus,Review,UserResponse,Tag


admin.site.register(Book)
admin.site.register(Author)
admin.site.register(Question)
admin.site.register(Answer)
admin.site.register(Tag)
admin.site.register(Review)
admin.site.register(ReadingStatus)
admin.site.register(UserResponse)