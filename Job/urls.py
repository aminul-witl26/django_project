from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('add_job/',views.add_job, name='add_job'),
    path('all_jobs/',views.all_jobs, name='all_jobs'),
    path('signle_job_view/<int:job_id>',views.single_job_view, name='single_job_view'),
    path('job_delete/<int:job_id>',views.job_delete, name='job_delete'),
    path('edit_job/<int:job_id>',views.edit_job, name='edit_job'),
    path('browse_job',views.browse_job, name='browse_job'),
]