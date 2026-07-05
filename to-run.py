from home.models import Student,School

stds = Student.objects.all()

for student in stds:
    print(student)
    print(student.name)
    print(student.age)
    print(student.instituition)
    print(student.course)
    print("=" * 50)

#create
from home.models import Student,School

from datetime import date
instituitionobj = School.objects.first()
Student.objects.create(
    name = "Saurab",
    roll = 12,
    phone = "9867663088",
    dob = date(2005,6,3),
    course = "BCA",
    email = "dhakalsaurab1234@gmail.com",
    address = "Pokhara",
    is_present = True,
    gender = "M",
    instituition = instituitionobj
)