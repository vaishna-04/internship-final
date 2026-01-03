from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Sum

from .models import Expense
from .forms import ExpenseForm


# -----------------------------
# ADD EXPENSE (DAY 4)
# -----------------------------
@login_required
def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('/expenses/list/')
    else:
        form = ExpenseForm()

    return render(request, 'expenses/add_expense.html', {'form': form})


# -----------------------------
# LIST + FILTER EXPENSES (DAY 5 & DAY 8)
# -----------------------------
@login_required
def expense_list(request):
    expenses = Expense.objects.filter(user=request.user)

    # Filter by category (if selected)
    category = request.GET.get('category')
    if category:
        expenses = expenses.filter(category=category)

    # Total expense (after filtering)
    total_expense = expenses.aggregate(
        total=Sum('amount')
    )['total'] or 0

    # Get unique categories for dropdown
    categories = Expense.objects.filter(
        user=request.user
    ).values_list('category', flat=True).distinct()

    return render(
        request,
        'expenses/expense_list.html',
        {
            'expenses': expenses,
            'total_expense': total_expense,
            'categories': categories,
            'selected_category': category
        }
    )


# -----------------------------
# EDIT EXPENSE (DAY 6)
# -----------------------------
@login_required
def edit_expense(request, id):
    expense = get_object_or_404(
        Expense,
        id=id,
        user=request.user
    )

    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            return redirect('/expenses/list/')
    else:
        form = ExpenseForm(instance=expense)

    return render(
        request,
        'expenses/edit_expense.html',
        {'form': form}
    )


# -----------------------------
# DELETE EXPENSE (DAY 7)
# -----------------------------
@login_required
def delete_expense(request, id):
    expense = get_object_or_404(
        Expense,
        id=id,
        user=request.user
    )
    expense.delete()
    return redirect('/expenses/list/')



from django.utils.timezone import now
from django.db.models import Sum

@login_required
def dashboard(request):
    today = now().date()
    current_month = today.month
    current_year = today.year

    monthly_expenses = Expense.objects.filter(
        user=request.user,
        date__month=current_month,
        date__year=current_year
    )

    monthly_total = monthly_expenses.aggregate(
        total=Sum('amount')
    )['total'] or 0

    return render(
        request,
        'expenses/dashboard.html',
        {
            'monthly_total': monthly_total,
        }
    )
