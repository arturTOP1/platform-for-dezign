from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator


class User(AbstractUser):
    class Role(models.TextChoices):
        BUYER = 'buyer', _('Покупатель')
        DESIGNER = 'designer', _('Дизайнер')
        ADMIN = 'admin', _('Администратор')

    role = models.CharField(_('роль'), max_length=15, choices=Role.choices, default=Role.BUYER)
    bio = models.TextField(_('о себе'), blank=True)
    avatar = models.ImageField(_('аватар'), upload_to='avatars/', null=True, blank=True)
    portfolio_url = models.URLField(_('портфолио'), blank=True)
    balance = models.DecimalField(_('баланс'), max_digits=10, decimal_places=2, default=0.00, validators=[MinValueValidator(0)])

    def __str__(self):
        return f"{self.username} ({self.role})"