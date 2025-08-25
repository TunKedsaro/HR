from django.http.response import HttpResponse
from django.shortcuts import render

# Create your views here.
def home(request):
    return HttpResponse("""
    <h1>HR internal project</h1>
    <h3>Input CV/Resume here !!!</h3>
    """)
def about(request):
    return HttpResponse("""
                        <h1>This project is internal HR project</h1>
                        <li>resume/cv inputs</li>
                        <li>Model extraction</li>
                        <li>list any detail than you want</li>
                """)