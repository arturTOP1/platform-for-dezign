from django.db import models
from django.utils.translation import gettext_lazy as _


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', _('Ожидает оплаты')
        PAID = 'paid', _('Оплачен')
        COMPLETED = 'completed', _('Завершён')
        CANCELLED = 'cancelled', _('Отменён')
        REFUNDED = 'refunded', _('Возврат')

    buyer = models.ForeignKey('accounts.User', on_delete=models.PROTECT, related_name='orders')
    total_amount = models.DecimalField(_('итоговая сумма'), max_digits=10, decimal_places=2)
    status = models.CharField(_('статус'), max_length=15, choices=Status.choices, default=Status.PENDING)
    payment_intent_id = models.CharField(_('ID платежа Stripe/PayPal'), max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    def __str__(self):
        return f"Заказ #{self.pk} | {self.buyer.username}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    work = models.ForeignKey('catalog.Work', on_delete=models.PROTECT)
    price_at_purchase = models.DecimalField(_('цена на момент покупки'), max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.work.title} в заказе #{self.order.pk}"