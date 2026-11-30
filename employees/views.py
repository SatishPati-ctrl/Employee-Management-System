from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import EmployeeForm
from .models import Employee

@login_required
def dashboard(request):
    context = {
        "total_employees": Employee.objects.count(),
        "active_employees": Employee.objects.filter(status="Active").count(),
        "inactive_employees": Employee.objects.filter(status="Inactive").count(),
        "recent_employees": Employee.objects.order_by("-created_at")[:5],
    }
    return render(request, "employees/dashboard.html", context)

@login_required
def employee_list(request):
    query = request.GET.get("q", "").strip()
    employees = Employee.objects.all()
    if query:
        employees = employees.filter(
            Q(employee_id__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(email__icontains=query) |
            Q(department__icontains=query) |
            Q(designation__icontains=query)
        )
    page_obj = Paginator(employees, 8).get_page(request.GET.get("page"))
    return render(request, "employees/employee_list.html", {"page_obj": page_obj, "query": query})

@login_required
def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, "employees/employee_detail.html", {"employee": employee})

@login_required
def employee_create(request):
    form = EmployeeForm(request.POST or None)
    if form.is_valid():
        employee = form.save()
        messages.success(request, "Employee added successfully.")
        return redirect("employee_detail", pk=employee.pk)
    return render(request, "employees/employee_form.html", {"form": form, "title": "Add Employee"})

@login_required
def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    form = EmployeeForm(request.POST or None, instance=employee)
    if form.is_valid():
        form.save()
        messages.success(request, "Employee details updated successfully.")
        return redirect("employee_detail", pk=employee.pk)
    return render(request, "employees/employee_form.html", {"form": form, "title": "Edit Employee"})

@login_required
def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == "POST":
        employee.delete()
        messages.success(request, "Employee deleted successfully.")
        return redirect("employee_list")
    return render(request, "employees/employee_confirm_delete.html", {"employee": employee})

def logout_view(request):
    logout(request)
    return redirect("login")
