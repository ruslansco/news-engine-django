from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=32, blank=True, null=True)
    nickname = models.CharField(max_length=32, blank=False, null=False)

    avatar = models.ImageField(default='default.jpg', upload_to='profile_images')
    bio = models.TextField()
    
    def __str__(self):
        return self.user.username


"""
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()

class Source(models.Model):
    source_id = models.AutoField(primary_key=True)
    source_name = models.CharField(max_length=256)
    source_url = models.CharField(max_length=256)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.source_name
    def __repr__(self):
        return self.source_name

class Article(models.Model):
    source = models.ForeignKey(Source, blank=True, null=False, on_delete=models.CASCADE)
    article_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=256, null=False)
    summary = models.TextField(null=False) 
    content = models.TextField(null=False)   
    score = models.FloatField(blank=True, null=True, validators=[MinValueValidator(0), MaxValueValidator(10)])
    original_source_url = models.CharField(max_length=512, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    def __repr__(self):
        return self.title
    
    def get_fields(self):
        return [(field.verbose_title, field.value_from_object(self))
                
                if field.verbose_title != 'source' 
                
                else 
                    (field.verbose_title, 
                    Source.objects.get(pk=field.value_from_object(self)).title)
                
                for field in self.__class__._meta.fields[1:]
            ]

class ArticleViewCount(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    views = models.PositiveIntegerField()
    """