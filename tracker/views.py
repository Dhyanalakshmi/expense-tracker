from django.shortcuts import render,redirect
from .models import Expense
from .forms import ExpenseForm

# Create your views here.
def home(request):
    expenses = Expense.objects.all().order_by('-date')
    total = sum(e.amount for e in expenses)
    return render(request, 'tracker/home.html', {'expenses': expenses, 'total': total})

def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ExpenseForm()
    return render(request, 'tracker/add_expense.html', {'form': form})