import json
from django.http import JsonResponse
from .models import Student

def student_list(request):

    # GET API
    if request.method == "GET":

        students = Student.objects.all()

        data = []

        for student in students:
            data.append({
                "id": student.id,
                "name": student.name,
                "age": student.age,
                
            })

        return JsonResponse(data, safe=False)

    # POST API
    elif request.method == "POST":

        body = json.loads(request.body)

        student = Student.objects.create(
            name=body['name'],
            age=body['age'],
           
        )

        return JsonResponse({
            "message": "Student Added Successfully",
            "id": student.id
        })