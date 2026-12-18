from django.shortcuts import render

def discounts(request):
    data = {
        "may": "В червні знижка 10 відсотків від чеку більше 2х абонементів",
        "september": "В вересні знижка 20 відсотків для людей молодше 35 років",
        "november": "В жовтні знижка 50 відсотків для дітей молодше 14 років"
    }
    return render(request, "events/discounts.html", context=data)
