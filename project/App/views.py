from urllib import request
from django.shortcuts import render,HttpResponse,redirect
from django.db.models import F,Q
from django.db.models import Sum,Max,Min,Count,Avg
from .models import *
from .froms import*
# Create your views here.

def student_details(requset):
    data=Student.objects.all()
    new_data=Student.objects.filter(grade__gt=90)
    order=Student.objects.order_by('grade')
    Name=''

    if requset.method == 'POST':
        Name=requset.POST.get('name')
    search=Student.objects.filter(name__icontains=Name)

    return render(requset,'student.html',{'data':data,'new_data':new_data,'order':order,'search':search})   



def patient_details(request):
    data = Patient.objects.all()
    old_data = Patient.objects.filter(age__gt=60)
    doctor_data = Patient.objects.filter(doctor='Dr.Ravi')
    admitted_data = Patient.objects.filter(status='Admitted')
    high_bill = Patient.objects.filter(bill_amount__gt=F('room_no') * 1000)
    diseases = Patient.objects.values_list('disease', flat=True).distinct()
    female_fever = Patient.objects.filter(gender='Female', disease='Fever')

    name = ''
    search = None
    if request.method == 'POST':
        name = request.POST.get('name')
        search = Patient.objects.filter(name__icontains=name)

    return render(request, 'patients.html', {
        'data': data,
        'old_data': old_data,
        'doctor_data': doctor_data,
        'admitted_data': admitted_data,
        'high_bill': high_bill,
        'diseases': diseases,
        'female_fever': female_fever,
        'search': search,
    })
 


#--------------------------------------------------------------------------------
 
def show_books(request):
    books = Book.objects.all()
    search = request.GET.get("search")
    if search:
        books = books.filter(author__icontains=search)
    return render(request, "show_books.html", {"books": books})


# Add Book
def add_book(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("show_books")
    else:
        form = BookForm()
    return render(request, "add_book.html", {"form": form})


# Edit Book
def edit_book(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect("show_books")
    else:
        form = BookForm(instance=book)
    return render(request, "edit_book.html", {"form": form})


# Delete Book
def delete_book(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect("show_books")


# Dashboard (Filters + Aggregation)
def dashboard(request):
    search = request.GET.get("search")
    books = Book.objects.all()

    if search:
        books = books.filter(author__icontains=search)

    context = {
        "available_books": Book.objects.filter(is_available=True),
        "ordered_books": Book.objects.order_by("-price"),
        "category_count": Book.objects.values("category").annotate(total=Count("id")),
        "avg_price": Book.objects.aggregate(Avg("price")),
        "total_books": Book.objects.count(),
        "latest_books": Book.objects.order_by("-published_date")[:5],
        "books": books,
    }
    return render(request, "dashboard.html", context)

 
 





 



 








    
