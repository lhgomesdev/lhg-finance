from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("transacoes/", views.TransactionListView.as_view(), name="transaction-list"),
    path("transacoes/nova/", views.TransactionCreateView.as_view(), name="transaction-create"),
    path("transacoes/<int:pk>/editar/", views.TransactionUpdateView.as_view(), name="transaction-update"),
    path("transacoes/<int:pk>/excluir/", views.TransactionDeleteView.as_view(), name="transaction-delete"),
    path("recorrentes/", views.RecurrenceListView.as_view(), name="recurrence-list"),
    path("recorrentes/nova/", views.RecurrenceCreateView.as_view(), name="recurrence-create"),
    path("recorrentes/<int:pk>/editar/", views.RecurrenceUpdateView.as_view(), name="recurrence-update"),
    path("recorrentes/<int:pk>/excluir/", views.RecurrenceDeleteView.as_view(), name="recurrence-delete"),
]
