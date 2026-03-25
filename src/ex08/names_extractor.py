import sys

def input():
    if len(sys.argv) != 2:
        return

    input_file = sys.argv[1]
    
    with open(input_file, 'r') as f:
        emails = f.read().splitlines()
        
    with open('employees.tsv', 'w') as out:
        out.write("Name\tSurname\tE-mail\n")
            
        for email in emails:        
            full_name = email.split('@')[0]
            name_parts = full_name.split('.')
            name = name_parts[0].capitalize()
            surname = name_parts[1].capitalize()
            out.write(f"{name}\t{surname}\t{email}\n")                   

if __name__ == "__main__":
    input()