from django.shortcuts import render


def home(request):
     students=[
         {
             'id':1,
             'name':'mohamed',
             'age':20
         },
         {
             'id':2,
             'name':'ahmed',
             'age':21
         },
         {
             'id':3,
             'name':'mostafa',
             'age':22
         },
         {
             'id':4,
             'name':'hamed',
             'age':23
             
         }
         
         
     ]
     context={
         'name':'mohamed',
         'age':21,
         'adress':'cairo',
         'phone':'01144831055',
         'student':students
     }
     return render(request,'home.html',context) 

def contact(request):
    return render(request,'contact.html')

def about(request):

    return render(request,'about.html')

def cources(request):

    return render(request,'cources.html')



# Create your views here.
