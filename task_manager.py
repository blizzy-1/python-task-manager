task_info = []

#add function
def add():
    new_task_description = input("Input a new task description")
    if new_task_description == "":
        print(f"You didn't enter a valid description. Please recheck and try again")
    else:
        task_descript = {"description":new_task_description, "completed": False}
        task_info.append(task_descript)


#to display a task
def view():
    #check if list is empty
    if not task_info:
        print("You don't have a task yet.")
    else:
        for index, x in enumerate(task_info):
            #conditional to check if status is complete
            if x["completed"] == False:
                status = "[Not completed]"
            else:
                status = "[Completed]"
            body = x["description"]
            serial = index + 1
            print(f"{serial}. | {body} | {status}")
            
def complete():
    view()
    number_of_tasks_to_be_completed = input("Enter the number of the task you want to complete. Please note, you can't enter a value if you have no task")
    try:
        number_to_int = int(number_of_tasks_to_be_completed)
    except:
        print(f"Ensure the value entered is a number")
    if (number_to_int > 0) and (number_to_int <= len(task_info)):
        number_to_int -= 1
        affected_task = task_info[number_to_int]
        affected_task["completed"] = True
        print(f"Task Completed!")
    else:
        print(f"The value provided is out of the valid range")

def delete():
    view()
    if not task_info:
        print("You can't delete an empty task")
    else:
        del_num = int(input("Enter the number of the task you'd like to delete"))
    #condition statement to make sure the number is within range
        if (del_num > 0) and (del_num <= len(task_info)):
            del_num -= 1
            task_info.pop(del_num)
        else:
            print(f"The value entered is out of range, please make sure you entered a correct number!")

while True:

    #menu printed on the page
    menu = """
    Click on '1' to view.
    Click on '2' to Add.
    Click on '3' to Complete a task.
    Click on '4' to delete a task.
    Click on '5' to Exit."""

    print(menu)

    #user input
    user_input = input("Enter a number to choose a menu")

    #loop through options
    if user_input == "1":
        view()
    elif user_input == "2":
        add()
    elif user_input == "3":
        complete()
    elif user_input == "4":
        delete()
    elif user_input == "5":
        break
    else:
        print("You have entered an invalid option. Kindly follow the instructions above")

