from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum
from django.utils import timezone
from django.http import HttpResponse
import csv
from .models import Transaction, Category
from budgets.models import Budget
from .forms import TransactionForm

def home(request):
    """Главная - редиректит неавторизованных на логин"""
    if not request.user.is_authenticated:
        return redirect('/accounts/login/?next=/dashboard/')
    return redirect('dashboard')

@login_required
def dashboard(request):
    user = request.user
    
    if request.method == 'POST':
        form = TransactionForm(request.POST, user=user)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = user
            transaction.save()
            messages.success(request, '✅ Транзакция добавлена!')
            return redirect('dashboard')
    else:
        form = TransactionForm(user=user)
    
    total_income = Transaction.objects.filter(user=user, type='income').aggregate(Sum('amount'))['amount__sum'] or 0
    total_expense = Transaction.objects.filter(user=user, type='expense').aggregate(Sum('amount'))['amount__sum'] or 0
    balance = total_income - total_expense
    
    recent_transactions = Transaction.objects.filter(user=user).select_related('category')[:10]
    budgets = Budget.objects.filter(user=user)
    
    context = {
        'total_income': total_income,
        'total_expense': total_expense,
        'balance': balance,
        'recent_transactions': recent_transactions,
        'budgets': budgets,
        'form': form,
    }
    return render(request, 'core/dashboard.html', context)

@login_required
def transactions_history(request):
    user = request.user
    transactions = Transaction.objects.filter(user=user).select_related('category').order_by('-date')
    
    category_filter = request.GET.get('category')
    type_filter = request.GET.get('type')
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    
    if category_filter:
        transactions = transactions.filter(category__id=category_filter)
    if type_filter:
        transactions = transactions.filter(type=type_filter)
    if date_from:
        transactions = transactions.filter(date__gte=date_from)
    if date_to:
        transactions = transactions.filter(date__lte=date_to)
    
    context = {
        'transactions': transactions,
        'categories': Category.objects.filter(user=user),
        'type_filter': type_filter,
        'category_filter': category_filter,
        'date_from': date_from,
        'date_to': date_to,
    }
    return render(request, 'core/transactions.html', context)

@login_required
def export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="transactions.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['Дата', 'Тип', 'Сумма', 'Валюта', 'Категория', 'Описание'])
    
    for t in Transaction.objects.filter(user=request.user).order_by('-date'):
        writer.writerow([t.date, t.get_type_display(), t.amount, t.currency, t.category.name, t.description])
    
    return response
