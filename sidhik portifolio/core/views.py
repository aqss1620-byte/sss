from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def home(request):
    if not request.user.is_authenticated:
        # User requested "Authentication Alert"
        messages.warning(request, "⚠️ ACCESS RESTRICTED ⚠️\n\nOnly the chosen ones (and signed-in users) can view the Superstar Portfolio.")
        return redirect('login')
    return render(request, 'core/home.html')

def metrics_api(request):
    return JsonResponse({
        'colors_used': random.choice(['∞', 'Many', 'Yes', 'All of them']),
        'professionalism': random.choice(['Fluctuating', 'Questionable', 'Vibing', 'Ascending']),
        'confusion_level': 'High'
    })

def gallery_view(request):
    if not request.session.get('is_premium'):
        return render(request, 'core/home.html', {
            'error': 'You must upgrade to Full Spectrum Mode to see the whales.'
        }) # Ideally redirect or show error overlay
    return render(request, 'core/gallery.html')

def resume_download(request):
    # Serving a text file that mimics a "Real" resume with funny twists
    content = """
    MOHAMMED SIDHIK P
    CSE Student | Full Stack Developer (MERN) | Python Programmer
    Email: mohammedsidhik2006@gmail.com | Phone: +91 9344769552
    Location: Tiruppur, Tamil Nadu
    
    --------------------------------------------------------------------------------
    PROFESSIONAL SUMMARY
    A passionate Computer Science student with hands-on experience in full stack development 
    using the MERN stack and Python. Skilled in building responsive UIs, creating backend 
    APIs, and integrating real-world features like payments. "Comfortable handling heavy loads."

    EDUCATION
    - B.E. CSE: Sri Shakthi Institute of Engineering and Technology (GPA: 7.81)
    - XII (HSE): Murugu Matriculation (84.01%)

    TECHNICAL SKILLS
    - Full Stack: React.js, Node.js, Express.js, PHP, HTML, CSS
    - Databases: MongoDB, MySQL, SQLite
    - Languages: Python, Java, C, JavaScript
    - Tools: Git, GitHub, VS Code, Expo ("Touching Private Members since 2023")

    PROJECTS
    1. NEXORA (MERN): E-Commerce platform with Razorpay integration.
    2. Sentiment Analysis (ML): NLP model using Random Forest.
    3. Medicine Reminder: React Native app with push notifications.
    4. Travel Management: PHP/MySQL booking portal.
    
    ACHIEVEMENTS
    - Finalist: Smart India Hackathon 2025
    - Elite Cert: NPTEL Python for Data Science
    - Award: "Handler of 18 Personalities"

    --------------------------------------------------------------------------------
    DISCLAIMER: This resume is technically accurate and emotionally optimized.
    """
    response = HttpResponse(content, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Mohammed_Sidhik_Resume.pdf"'
    return response
