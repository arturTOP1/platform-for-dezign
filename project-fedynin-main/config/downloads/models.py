from django.db import models
from django.utils.translation import gettext_lazy as _


class Download(models.Model):
    order_item = models.ForeignKey('orders.OrderItem', on_delete=models.CASCADE, related_name='downloads')
    downloaded_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(_('IP-адрес'), blank=True, null=True)
    user_agent = models.TextField(_('User-Agent'), blank=True)

    class Meta:
        ordering = ['-downloaded_at']

    def __str__(self):
        return f"Скачивание {self.order_item.work.title} ({self.downloaded_at})"