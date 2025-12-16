from django.contrib.auth.hashers import make_password,check_password
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import User_info,User_details
from .utils import verify_token,generate_token

@api_view(["POST"])
def user_register(request):
    user_name = request.data.get("user_name")
    user_email = request.data.get("user_email")
    password = request.data.get("password")
    phone_no = request.data.get("number")


    if not user_name or not user_email or not password or not phone_no:
        return Response({"error":"All fields are Required"},status = 400)

    if User_info.objects.filter(email=user_email).exists():
        return Response({"error":"User Already Exist"},status = 400)
    
    if User_info.objects.filter(phone_number=phone_no).exists():
        return Response({"error":"Mobile Number Already Exist"})
    
    try:
        user = User_info.objects.create(
            name = user_name,
            email = user_email,
            password = make_password(password),
            phone_number = phone_no
        )
    except Exception as e:
        return Response(f"{e}",status = 400)
    
    return Response({"error":"User Registered Successfully"},status=200)


@api_view(["POST"])
def user_login(request):
    user_email = request.data.get("email")
    user_password=request.data.get("password")

    try:
        user_data = User_info.objects.get(email=user_email)
    except User_info.DoesNotExist:
        return Response({"error":"User not found"},status=400)
    
    if not check_password(user_password,user_data.password):
        return Response({"error":"Invalid password"},status=400)
    
    return Response({
        "message":"Login Successfull",
        "token":"",
        "id":user_data.pk,
        "name":user_data.name,
        "email":user_data.email,
        "number":user_data.phone_number
    },status=200)

@api_view(["POST"])
def user_journals(request):
    user_email = request.data.get("email")
    user_age = request.data.get("age")
    user_weight = request.data.get("weight")
    user_height = request.data.get("height")
    gender = request.data.get("gender")


    if not user_email or not user_age or not user_weight or not user_height or not gender:
        return Response({"error": "All fields are required"}, status=400)

    try:
        user_data = User_info.objects.get(email=user_email)
    except User_info.DoesNotExist:
        return Response({"error": "User not found"}, status=400)
    
    data = User_details.objects.create(
        user_name=user_data,
        age=user_age,
        weight=user_weight,
        height=user_height,
        gender=gender
    )

    return Response({
        "message": "Details Saved Successfully",
        "data": {
            "age": data.age,
            "weight": data.weight,
            "height": data.height,
            "gender": data.gender
        }
    })

@api_view(["PUT"])
def update_journals(request,user_email):
    try:
        user_data=User_details.objects.get(user_name__email=user_email) 
    except User_details.DoesNotExist:
        return Response({"error":"User not found"},status=400)
    
    age = request.data.get("age")
    weight = request.data.get("weight")
    height = request.data.get("height")

    if not age or not weight or not height:
        return Response({"error":"All Fields are Required"},status=400)
    
    try:
        user_data.age = age
        user_data.weight=weight
        user_data.height=height
        user_data.save()
    except Exception as e:
        return Response({"error",f"e"},status=400)

    return Response("Data Updated Successfully",status=200)

@api_view(['DELETE'])
def user_delete(request,name):

    if not name:
        return Response({"error":"Name is Required"})
    
    try:
        user_data = User_info.objects.get(name=name)
    except User_info.DoesNotExist:
        return Response({"error":"User not found"})
    
    user_data.delete()

    return Response({"message":"User Deleted Successfully"},status=200)
