# შექმენით ფუნქცია generate_student, რომელსაც გადაეცემა პარამეტრად რიცხვი.
# და faker მოდულის გამოყენებით აგენერირებს სტუდენტის ინფორმაციას და აბრუნებს
# დიქტის სახით, მაგ: 
# {
#     "ID": (რა რიცხვიც გადაეცა პარამეტრად),
#     "first_name": "John",
#     "last_name": "Doe",
#     "age": 25
# }

# რათქმაუნდა სახელები და გვარები ხელით არ უნდა ჩამოწეროთ!
# ასაკი უნდა იყოს 18-დან 80-წლამდე შუალედში შემთხვევითი პრინციპით.

# შექმენით მეორე ფუნქცია generate_students, რომელსაც გადაეცემა რიცხვი  და დააბრუნებს ლისტს, 
# რომელშიც იმდენი ელემენტი იქნება, რა რიცხვიც გადაეცა ფუნქციას, ხოლო ელემენტები უნდა იყოს
# პირველი ფუნქციის ანუ generate_student-ის მიერ დაბრუნებული მნიშვნელობები.
# ყურადღება მიაქციეთ იმას, რომ ამ ლისტში არსებული დიქტის აიდები უნდა იწყებოდეს 1-დან და ავტომატურად იზრდებოდეს 1-ით!

# აუცილებლად გამოიყენეთ type hinting ფუნქციებზე!



from faker import Faker

fake = Faker()

def generate_student(student_id: int) :
    return {
        "ID": student_id,
        "Name": fake.first_name(),
        "Surname": fake.last_name(),
        "Age":  fake.random_int(18, 80),
    }

def generate_students(count: int) :
    students = []

    for id in range(1, count + 1):
        students.append(generate_student(id))

    return students

print(generate_students(3)) 
