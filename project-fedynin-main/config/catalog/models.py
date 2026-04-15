from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator


class Category(models.Model):
    name = models.CharField(_('название'), max_length=100, unique=True)
    slug = models.SlugField(_('слаг'), unique=True)
    parent = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='children')

    class Meta:
        verbose_name_plural = 'категории'
        ordering = ['name']

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(_('название'), max_length=50, unique=True)

    def __str__(self):
        return self.name


class Work(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'draft', _('Черновик')
        PUBLISHED = 'published', _('Опубликовано')
        ARCHIVED = 'archived', _('В архиве')

    title = models.CharField(_('заголовок'), max_length=200)
    description = models.TextField(_('описание'))
    price = models.DecimalField(_('цена'), max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    designer = models.ForeignKey(
        'accounts.User', on_delete=models.CASCADE, related_name='works',
        limit_choices_to={'role': 'designer'}
    )
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='works')
    tags = models.ManyToManyField(Tag, blank=True)
    preview_image = models.ImageField(_('превью'), upload_to='works/previews/')
    status = models.CharField(_('статус'), max_length=15, choices=Status.choices, default=Status.DRAFT)
    is_featured = models.BooleanField(_('рекомендовано'), default=False)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status', 'created_at']),
            models.Index(fields=['designer', 'status']),
        ]

    def __str__(self):
        return self.title


class WorkFile(models.Model):
    work = models.ForeignKey(Work, on_delete=models.CASCADE, related_name='files')
    file = models.FileField(_('файл'), upload_to='works/files/')
    file_type = models.CharField(_('тип файла'), max_length=20, blank=True, help_text='Например: PSD, AI, FIG, PDF')
    size_bytes = models.PositiveIntegerField(_('размер в байтах'), null=True, blank=True)

    def __str__(self):
        return f"{self.work.title} → {self.file.name}"