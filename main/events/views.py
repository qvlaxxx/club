from django.shortcuts import render

def home_view(request):
    data = {
        "title_home": "Привіт, це сайт нашого спортивного клуб KievGym",
    }
    return render(request, "events/home.html", context=data)

def contact(request):
    data = {
        "contact": "093111222"
    }
    return render(request, "events/contact.html", context=data)

def about(request):
        data = {
            "we": "Клуб GymKiev має десятки клубів по Україні ми самі кращі "
        }
        return render(request, "events/about.html", context=data)