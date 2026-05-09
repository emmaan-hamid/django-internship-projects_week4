from django.shortcuts import render
from .models import UserData

def user_form(request):

    message = ""

    if request.method == "POST":

        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        gender = request.POST.get('gender')

        # Save Data
        UserData.objects.create(
            full_name=full_name,
            email=email,
            age=age,
            gender=gender
        )

        message = "Data Saved Successfully!"

    return render(request, 'user_form.html', {'message': message})