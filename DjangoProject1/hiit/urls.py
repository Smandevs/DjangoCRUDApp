from django.urls import path
from . import views 

urlpatterns = [
    path('home', views.myFirstView, name='home'),
    path('aboutus',views.about_us, name='aboutus'),
    path('contactus', views.contact_us, name='contactus'),
    path('register', views.signup, name='signup'),
    path('', views.land_page, name='index'),
    # path('processFormData', views.processFormData, name='process_data'),
    path('processStaffData', views.processStaffData, name="processStaffData"),
    # path('delete/student', views.deleteRecord, name='delete_record'),
    path('edit/student/<int:id>', views.editStudent, name='edit_record'),
    path('update_student', views.processEditRequest, name='update_student')
]