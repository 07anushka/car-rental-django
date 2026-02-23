from django.shortcuts import render
import json
import razorpay
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from razorpay.errors import SignatureVerificationError
from .models import Booking, Payment
from django.utils import timezone
from django.core.mail import send_mail


def create_order(request, booking_id):

    booking = Booking.objects.get(id=booking_id)
    
    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    order = client.order.create({
        "amount": 50000,   # amount in paise (₹500)
        "currency": "INR",
        "payment_capture": 1
    })

    context = {
    "booking": booking,
    "order_id": order["id"],
    "razorpay_key": settings.RAZORPAY_KEY_ID,
    "amount": 500,
}

    return render(request, "payment.html", context)


@csrf_exempt
def verify_payment(request,booking_id):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid request method"}, status=400)

    try:
        data = json.loads(request.body)

        client = razorpay.Client(
            auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
        )

        params_dict = {
           "razorpay_order_id": data.get("razorpay_order_id"),
            "razorpay_payment_id": data.get("razorpay_payment_id"),
            "razorpay_signature": data.get("razorpay_signature"),
            }

        client.utility.verify_payment_signature(params_dict)
        booking = Booking.objects.get(id=booking_id)
        payment_data = client.payment.fetch(data["razorpay_payment_id"])
        payment_method =payment_data["method"]
        Payment.objects.create(
            booking=booking,
            amount=booking.total_amount,
            payment_method=payment_method,
            payment_status="completed",
            transaction_id=data["razorpay_payment_id"],
            paid_at=timezone.now()
                        )
        
        booking.status = "confirmed"
        booking.save()

        if booking.user.email:
            send_mail(
                subject="Booking Confirmed - CarRent",
                message=f"""
Hi {booking.user.username},

Your payment was successful 

Your booking has been confirmed.

Booking ID: {booking.id}
Car: {booking.car}
Start Date: {booking.start_date}
End Date: {booking.end_date}
Total Amount: ₹{booking.total_amount}

Thank you for choosing CarRent 
""",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[booking.user.email],
                fail_silently=True
            )
        return JsonResponse({"status": "success",
            "message": "Payment verified successfully"
        })
 
    except SignatureVerificationError:
        return JsonResponse({
            "status": "failure",
            "message": "Payment verification failed"
        }, status=400)

    except Exception as e:
        return JsonResponse({
            "status": "error",
            "message": str(e)
        }, status=500)


def payment_success(request,booking_id):
    booking = Booking.objects.get(id=booking_id)
    context = {
        "booking": booking,
    }
    return render(request, "payment_success.html",context)


def payment_failure(request):
    return render(request, "payment_failure.html")
