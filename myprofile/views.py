from django.shortcuts import render

def card(request):
    person = {
        'name': 'Angel Raj',
        'title': 'Full-Stack Developer',
        'company': 'Vetri IT Systems',
        'bio': 'I build web applications with Django and modern frontend stacks.',
        'email': 'tangelraj@gmail.com',
        'phone': '+91 98765 43210',
        'website': 'https://angel.dev',
        'location': 'Bengaluru, India',
        'socials': [
            {'name': 'GitHub', 'url': 'https://github.com/alex'},
            {'name': 'LinkedIn', 'url': 'https://linkedin.com/in/alex'},
        ]
    }
    return render(request, 'profile.html', {'person': person})
