def get_age(current_year, birth_year):
    return current_year - birth_year

def classify_age(age):
    if age < 13:
        return "child"
    if age <18:
        return "teen"
    if age < 50:
        return "adult"

    return"senior citizen"

def run_classifier():
    birth_year = int(input("Enter birth year : "))
    current_year = int(input("Enter current year :"))

    age = get_age(current_year , birth_year)

    print(classify_age(age))


