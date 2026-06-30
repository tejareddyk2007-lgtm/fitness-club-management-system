from django.shortcuts import render,redirect 
from .models import Member

def home(request):
    return render(request, 'home.html')




def view_members(request):
    members = Member.objects.all()

    return render(request, 'view_members.html', {'members': members})


def add_member(request):

    if request.method == "POST":

        name = request.POST['name']
        age = request.POST['age']
        gender = request.POST['gender']
        phone = request.POST['phone']
        email = request.POST['email']
        address = request.POST['address']
        joining_date = request.POST['joining_date']
        membership_plan = request.POST['membership_plan']

        Member.objects.create(
            name=name,
            age=age,
            gender=gender,
            phone=phone,
            email=email,
            address=address,
            joining_date=joining_date,
            membership_plan=membership_plan
        )

        return redirect('view_members')

    return render(request, 'add_member.html')


def edit_member(request, id):

    member = Member.objects.get(id=id)

    if request.method == "POST":

        member.name = request.POST['name']
        member.age = request.POST['age']
        member.gender = request.POST['gender']
        member.phone = request.POST['phone']
        member.email = request.POST['email']
        member.address = request.POST['address']
        member.joining_date = request.POST['joining_date']
        member.membership_plan = request.POST['membership_plan']

        member.save()

        return redirect('view_members')

    return render(request, 'edit_member.html', {'member': member})


def delete_member(request, id):

    member = Member.objects.get(id=id)

    member.delete()

    return redirect('view_members')