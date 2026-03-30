from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Habit
from .forms import HabitForm, RegisterForm

def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Account created! Login now.")
        return redirect('login')
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def home(request):
    habits = Habit.objects.filter(user=request.user)
    return render(request, 'accounts/home.html', {'habits': habits})

@login_required
def add_habit(request):
    form = HabitForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        habit = form.save(commit=False)
        habit.user = request.user
        habit.save()
        return redirect('home')
    return render(request, 'accounts/add_habit.html', {'form': form})

@login_required
def edit_habit(request, id):
    habit = get_object_or_404(Habit, id=id, user=request.user)
    form = HabitForm(request.POST or None, request.FILES or None, instance=habit)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'accounts/edit_habit.html', {'form': form})

@login_required
def delete_habit(request, id):
    habit = get_object_or_404(Habit, id=id, user=request.user)
    habit.delete()
    return redirect('home')