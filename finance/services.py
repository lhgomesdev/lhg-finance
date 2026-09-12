import calendar

from django.utils import timezone

from .models import Transaction


def generate_due_recurrences(user):
    """Cria, de forma idempotente, as transações do mês atual para cada
    recorrência ativa do usuário que ainda não tenha sido lançada."""
    today = timezone.localdate()
    last_day = calendar.monthrange(today.year, today.month)[1]

    already_generated = set(
        Transaction.objects.filter(
            user=user, date__year=today.year, date__month=today.month, recurrence_id__isnull=False,
        ).values_list("recurrence_id", flat=True)
    )

    due = user.recurrences.filter(active=True).exclude(pk__in=already_generated)
    Transaction.objects.bulk_create([
        Transaction(
            user=user,
            category=recurrence.category,
            recurrence=recurrence,
            description=recurrence.description,
            amount=recurrence.amount,
            date=today.replace(day=min(recurrence.day_of_month, last_day)),
            notes=recurrence.notes,
        )
        for recurrence in due
    ])
