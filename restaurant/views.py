# restaurant/views.py

from django.shortcuts import (
    render,
    redirect
)

from .models import (
    Food,
    Booking,
    Order,
    Contact
)


def home(request):

    foods = Food.objects.all()

    if request.method == 'POST':

        # Contact Form

        if request.POST.get('message'):

            Contact.objects.create(

                name=request.POST.get(
                'name'),

                email=request.POST.get(
                'email'),

                message=request.POST.get(
                'message')

            )

            return redirect('/')

        # Booking Form

        elif request.POST.get('date'):

            Booking.objects.create(

                name=request.POST.get(
                'name'),

                phone=request.POST.get(
                'phone'),

                date=request.POST.get(
                'date'),

                time=request.POST.get(
                'time'),

                guests=request.POST.get(
                'guests')

            )

            return redirect('/')

    context = {

        'foods': foods

    }

    return render(
        request,
        'index.html',
        context
    )


def about(request):

    return render(
        request,
        'about.html'
    )


def payment(request):

    if request.method == 'POST':

        order = Order.objects.create(

            food=request.POST.get(
            'food'),

            name=request.POST.get(
            'name'),

            phone=request.POST.get(
            'phone'),

            quantity=request.POST.get(
            'quantity'),

            payment_method='Pending',

            payment_status='Pending'

        )

        request.session[
        'order_id'] = order.id

        food = request.POST.get(
        'food')

        quantity = int(
        request.POST.get(
        'quantity'))

        price = int(
        request.POST.get(
        'price'))

        total = quantity * price

        context = {

            'food': food,

            'quantity': quantity,

            'total': total

        }

        return render(
            request,
            'payment.html',
            context
        )

    return redirect('/')


def success(request):

    order_id = request.session.get(
    'order_id')

    if order_id:

        order = Order.objects.get(
        id=order_id)

        order.payment_status = 'Paid'

        order.payment_method = (
        request.POST.get(
        'payment_method'))

        order.save()

    return render(
        request,
        'success.html'
    )