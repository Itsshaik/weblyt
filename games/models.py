from django.db import models
from django.utils.text import slugify
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, default='🎮')
    color = models.CharField(max_length=20, default='#6c63ff')
    order = models.IntegerField(default=0)

    class Meta:
        verbose_name_plural = 'categories'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('category', kwargs={'slug': self.slug})


class Tag(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Game(models.Model):
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Pending Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    short_description = models.CharField(max_length=300, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='games')
    tags = models.ManyToManyField(Tag, blank=True, related_name='games')

    thumbnail = models.CharField(max_length=500, blank=True, help_text='URL or path to thumbnail image')
    thumbnail_color = models.CharField(max_length=20, default='#6c63ff', help_text='Fallback gradient color')

    # game_url is auto-populated from uploaded files; admins can also set it manually
    game_url = models.CharField(max_length=500, blank=True, help_text='Auto-set from uploaded file, or enter a direct URL')
    is_external = models.BooleanField(default=False)

    developer = models.CharField(max_length=100, blank=True)
    developer_email = models.EmailField(blank=True, help_text='Contact email for the developer')
    instructions = models.TextField(blank=True)
    controls = models.CharField(max_length=500, blank=True)
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='medium')

    upload_status = models.CharField(
        max_length=10, choices=STATUS_CHOICES, default='approved',
        help_text='Review status for uploaded games'
    )
    uploaded_path = models.CharField(
        max_length=500, blank=True,
        help_text='Server path to the extracted game directory'
    )

    play_count = models.IntegerField(default=0)
    rating = models.FloatField(default=4.0)
    rating_count = models.IntegerField(default=0)

    is_featured = models.BooleanField(default=False)
    is_new = models.BooleanField(default=True)
    is_trending = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.CharField(max_length=300, blank=True)
    meta_keywords = models.CharField(max_length=500, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        if not self.meta_title:
            self.meta_title = f'Play {self.title} - Free Online Game | GameHub'
        if not self.meta_description:
            self.meta_description = self.short_description or self.description[:160]
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('game_detail', kwargs={'slug': self.slug})

    def increment_plays(self):
        self.play_count += 1
        self.save(update_fields=['play_count'])

    @property
    def star_rating(self):
        return round(self.rating * 2) / 2

    @property
    def rating_percentage(self):
        return (self.rating / 5) * 100
