from pyscript import display, document

def account_verify(e):
    document.getElementById('output').innerHTML = '' 
    
    username = document.getElementById('input1').value

    password = document.getElementById('input2').value


    if len(password) >= 10 and len(username) >= 7: 
        if not password.isalpha():
            if password.isdigit(): 
                display(f"Your username is eligible. Your password must contain both letters and numbers. Please add letters.", target="output")
    
            else:
                display(f"Welcome {username}! You have signed up.", target="output")

        elif password.isalpha():
            display(f"Your username is eligible. Your password must contain both letters and numbers. Please add numbers.", target="output")

    elif not len(password) >= 10 and len(username) >= 7:
            display(f"Your username is eligible. But your password needs to be 10 characters or more.", target="output")
    
    elif not len(password) >= 10 and not len(username) >= 7:
            display(f"Your username must be 7 characters or more and your password must be 10 characters or more.", target="output")
    
    elif len(password) >= 10 and not len(username) >= 7:
            display(f"Your username must be 7 characters or more.", target="output")

    