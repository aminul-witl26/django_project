from django.shortcuts import get_object_or_404, render, redirect

from django.contrib import messages

#from django.db.models import Q 


from .models import Job

# Create your views here.
def home(request):
    return render(request,'Jobs/index.html')

def add_job(request):
    
    if request.method == "POST":
        title = request.POST.get('title')
        name = request.POST.get('company_name')
        logo = request.FILES.get('logo')
        openings = request.POST.get('openings')
        category = request.POST.get('category')
        description = request.POST.get('description')
        skills = request.POST.get('skills')
        
        Job.objects.create(
            job_title = title,
            company_name = name,
            company_logo = logo,
            vacancy = openings,
            category = category,
            description = description,
            skills = skills
        )
        
        messages.success(request, 'Job Successfully Added!')

        return redirect('all_jobs')
        
    
    return render(request, 'jobs/add_job.html')


def all_jobs(request):
    
    jobs_data = Job.objects.all()
    context = {
        'jobs' : jobs_data,
    }

    return render(request,'jobs/all_jobs.html',context)

def single_job_view(request, job_id):
    job_data = get_object_or_404(Job, id=job_id)
    context = {
        'job' : job_data

    }

    return render(request, 'jobs/single_job_view.html', context)

def job_delete(request, job_id):
    job = Job.objects.filter(id=job_id)
    job.delete()
    messages.success(request,'Job deleted successfully')
    return redirect('all_jobs')

def edit_job(request, job_id):
    job_data = get_object_or_404(Job, id=job_id)
    if request.method == "POST":
        job_data.job_title = request.POST.get('title')
        job_data.company_name = request.POST.get('company_name')

        if request.FILES.get('logo'):
            job_data.company_logo = request.FILES.get('logo')

        

        job_data.vacancy = request.POST.get('openings')
        job_data.category = request.POST.get('category')
        job_data.description = request.POST.get('description')
        job_data.skills = request.POST.get('skills')

        job_data.save()

        messages.success(request,'Job Updated Succesfully')
        return redirect('all_jobs')    


    context = {
        'job' : job_data
    }
    return render(request, 'jobs/edit_job.html', context)

def browse_job(request):

    jobs_data = Job.objects.all()
    context = {
        'jobs' : jobs_data,
    }
    return render(request, 'jobs/browse_job.html', context)
