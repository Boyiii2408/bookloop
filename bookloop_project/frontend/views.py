from django.shortcuts import render

def dashboard(request):
    """
    Renders the premium Textbook Exchange single-page dashboard.
    """
    return render(request, 'frontend/index.html')
