from django.shortcuts import render
from .forms import EventRegistrationForm

def register_event(request):
    success = False

    if request.method == 'POST':
        form = EventRegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            success = True
            form = EventRegistrationForm()
    else:
        form = EventRegistrationForm()

    return render(request, 'events/register_event.html', {
        'form': form,
        'success': success
    })
# Create your views here.
