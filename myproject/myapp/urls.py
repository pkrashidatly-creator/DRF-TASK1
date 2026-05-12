# from django.urls import path,include
# # from .views import book_list,book_detail
# from rest_framework.routers import DefaultRouter
# from .views import ProfileView
# router = DefaultRouter()
# router.register('', ProfileView, basename='book')

# urlpatterns = [
#     path('hi/', include(router.urls)),
# ]

# from django.urls import path
# from .views import ProfileView

# urlpatterns = [
#     path('hi/', ProfileView.as_view()),
# ]
# from django.urls import path
# from rest_framework.authtoken.views import obtain_auth_token
# from .views import StudentView


# urlpatterns = [
#    path('api-token-auth/', obtain_auth_token),
#     path('students/', StudentView.as_view()),

# ]
from django.urls import path
from .views import student_list

urlpatterns = [
    path('students/', student_list),
]