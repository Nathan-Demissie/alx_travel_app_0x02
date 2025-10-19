import requests
from django.http import JsonResponse
from .models import Payment
import os

def initiate_payment(request):
    data = {
        "amount": request.POST.get("amount"),
        "currency": "ETB",
        "email": request.POST.get("email"),
        "first_name": request.POST.get("first_name"),
        "last_name": request.POST.get("last_name"),
        "tx_ref": request.POST.get("booking_reference"),
        "callback_url": "https://yourdomain.com/verify-payment",
        "return_url": "https://yourdomain.com/payment-complete"
    }

    headers = {
        "Authorization": f"Bearer {os.getenv('CHAPA_SECRET_KEY')}"
    }

    response = requests.post("https://api.chapa.co/v1/transaction/initialize", json=data, headers=headers)
    res_data = response.json()

    if res_data.get("status") == "success":
        Payment.objects.create(
            booking_reference=data["tx_ref"],
            amount=data["amount"],
            transaction_id=res_data["data"]["tx_ref"],
            status="Pending"
        )
        return JsonResponse({"checkout_url": res_data["data"]["checkout_url"]})
    return JsonResponse({"error": res_data.get("message")}, status=400)

import requests
from django.http import JsonResponse
from .models import Payment
import os

def initiate_payment(request):
    data = {
        "amount": request.POST.get("amount"),
        "currency": "ETB",
        "email": request.POST.get("email"),
        "first_name": request.POST.get("first_name"),
        "last_name": request.POST.get("last_name"),
        "tx_ref": request.POST.get("booking_reference"),
        "callback_url": "https://yourdomain.com/verify-payment",
        "return_url": "https://yourdomain.com/payment-complete"
    }

    headers = {
        "Authorization": f"Bearer {os.getenv('CHAPA_SECRET_KEY')}"
    }

    response = requests.post("https://api.chapa.co/v1/transaction/initialize", json=data, headers=headers)
    res_data = response.json()

    if res_data.get("status") == "success":
        Payment.objects.create(
            booking_reference=data["tx_ref"],
            amount=data["amount"],
            transaction_id=res_data["data"]["tx_ref"],
            status="Pending"
        )
        return JsonResponse({"checkout_url": res_data["data"]["checkout_url"]})
    return JsonResponse({"error": res_data.get("message")}, status=400)
