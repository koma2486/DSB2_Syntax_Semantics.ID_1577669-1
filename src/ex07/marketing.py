import sys

clients = [
    'andrew@gmail.com', 'jessica@gmail.com', 'ted@mosby.com',
    'john@snow.is', 'bill_gates@live.com', 'mark@facebook.com',
    'elon@paypal.com', 'jessica@gmail.com'
]
participants = [
    'walter@heisenberg.com', 'vasily@mail.ru', 'pinkman@yo.org', 
    'jessica@gmail.com', 'elon@paypal.com', 'pinkman@yo.org', 
    'mr@robot.gov', 'eleven@yahoo.com'
]
recipients = [
    'andrew@gmail.com', 'jessica@gmail.com', 'john@snow.is'
]


def get_set():
    return set(clients), set(participants), set(recipients)

def call_center():
    get_clients, _, get_recipients = get_set()
    return list(get_clients - get_recipients)

def potential_clients():
    get_clients, get_participants, _ = get_set()
    return list(get_participants - get_clients)


def loyalty_program():
    get_clients, get_participants, _  = get_set()
    return list(get_clients - get_participants)


def input():
    if len(sys.argv) != 2:
        return
    task = sys.argv[1]

    functia = {
        'call_center': call_center,
        'potential_clients': potential_clients,
        'loyalty_program': loyalty_program
    }
    try:
        if task not in ['call_center', 'potential_clients', 'loyalty_program']:
            raise ValueError(f"Задачи '{task}' не существует.")
        else:
            result = functia[task]()
            print(result)
    except ValueError as error:
        print(error)
        sys.exit(1)        

if __name__ == "__main__":
    input()        
        
    
    
