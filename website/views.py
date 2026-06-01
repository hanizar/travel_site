from django.shortcuts import render
from django.http import HttpResponse, JsonResponse, HttpResponseRedirect
from website.models import Contact
# from testSite.forms import NameForm, ContactForm, NewsLetterForm

def index_view(request):
    # return HttpResponse('<h1> Home Page<h1>')
    return render(request, 'website/index.html')

# def test_view(request):
#     return JsonResponse({'name': 'test'})

def about_view(request):
    # return HttpResponse('<h1> About Page<h1>')
    return render(request, 'website/about.html')

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(data = request.POST)
        if form.is_valid():
            form.save()
    form = ContactForm()
        # form = ContactForm(request.POST)
    # return HttpResponse('<h1> Contact Page<h1>')
    return render(request, 'website/contact.html', {'form': form})

# def test_view(request):
#     return HttpResponse('website/test.html', {'name':'hani', 'family':'zar'})

# def newsletter_view(request):
#     if request.method == 'POST':
#         form = NewsLetterForm(request.POST)
#         if form.is_valid():
#             form.save()
#             HttpResponseRedirect('/')
#     else:
#         return HttpResponseRedirect('/')