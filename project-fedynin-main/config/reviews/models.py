from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator, MaxValueValidator


class Review(models.Model):
    work = models.ForeignKey('catalog.Work', on_delete=models.CASCADE, related_name='reviews')
    author = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='given_reviews')
    rating = models.PositiveIntegerField(_('оценка'), validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(_('комментарий'), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['work', 'author'], name='unique_work_author_review')
        ]
        ordering = ['-created_at']

    def __str__(self):
        return f"Отзыв от {self.author.username} на {self.work.title}"