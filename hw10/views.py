from django.shortcuts import render
from .models import Contact

def contact_view(request):
    if request.method == "POST":
        print("FORM SUBMITTED")  # 👈 check terminal

        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")

        Contact.objects.create(
            full_name=full_name,
            email=email,
            phone=phone
        )

        return render(request, "thank_you.html", {
            "full_name": full_name
        })

    return render(request, "contact.html")
