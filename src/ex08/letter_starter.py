import sys

def input():
    if len(sys.argv) != 2:
        return

    target_email = sys.argv[1]
    
    with open('employees.tsv', 'r') as f:
        lines = f.readlines()[1:]     
    for line in lines:
        name, surname, email = line.strip().split('\t')
        if email == target_email:
            print(f"Уважаемый {email}, добро пожаловать в нашу команду! Мы уверены, что нам будет приятно с вами работать. Это обязательное условие для профессионалов, которых нанимает наша компания.")
            break

if __name__ == "__main__":
    input()