import os


student_list = [{'student': 'ali', 'codemeli':123456,'moadel':15},
                {'student': 'reza', 'codemeli':23456,'moadel':12.5},
                {'student': 'hasani', 'codemeli':34567,'moadel':18}]

def add_student_info(name,codemeli,moadel,student_list):
    students = {'student': name, 'codemeli':codemeli,'moadel':moadel}
    student_list.append(students)
    print('student sabt shod')
    return student_list


def show_student_list(student_list):
    for item in student_list:
        print(item)


def find_student_codemeli(find_codemeli,student_list):
    for item in student_list:
        if item.get('codemeli') == find_codemeli:
            print(item)

def remove_student(removitem,student_list: list):
    for index,item in enumerate(student_list):
        if item.get('student') == removitem:
            student_list.remove(item)
            print('student has been removed')
            return student_list

def show_all_students(student_list):
    print(len(student_list))

            
def max_moadel(student_list):
    max_moadel = student_list[0]['moadel']
    max_moadel_index = 0
    for index , value in enumerate(student_list):
        if value['moadel'] >= max_moadel:
            max_moadel_index = index
    return student_list[max_moadel_index]

def min_moadel(student_list):
    min_moadel = student_list[0]['moadel']
    min_moadel_index = 0
    for index , value in enumerate(student_list):
        if value['moadel'] <= min_moadel:
            min_moadel_index = index
    return student_list[min_moadel_index]
    

while True:
    print ('1. add student \n'
           '2. show student _list\n'
           '3. find student with codemeli\n'
           '4. remove student\n'
           '5. show all student list\n'
           '6. show max and min students moadel\n' )
    print ('shomare item morede nazar ra vared konid : ')
    menu_item = int(input())
    os.system('cls')
    match menu_item:
        case 1:
            name = input('name stu ra vared konid :')
            codemeli = int(input('codemeli stu ra vared konid :'))
            moadel = float(input('moadel stu ra vared konid :'))
            add_student_info(name,codemeli,moadel,student_list)
            input('Enter any char to return to menu\n')
            os.system('cls')
        case 2:
            show_student_list(student_list)
            input('Enter any char to return to menu\n')
            os.system('cls')
        case 3:
            find_codemeli = int(input('code meli morede naza ra vared konid :'))
            find_student_codemeli(find_codemeli,student_list)
            input('Enter any char to return to menu\n')
            os.system('cls')
        case 4:
            removitem = input('enter the student that want to remove :')
            remove_student(removitem,student_list)
            input('Enter any char to return to menu\n')
            os.system('cls')
        case 5:
            show_all_students(student_list)
            input('Enter any char to return to menu\n')
            os.system('cls')
        case 6:
            minmoadel = min_moadel(student_list)
            maxmoadel = max_moadel(student_list)
            print(f"{minmoadel['student']} {minmoadel['moadel']}\n{maxmoadel['student']} {maxmoadel['moadel']}")
            input('Enter any char to return to menu\n')
            os.system('cls')

        case _:
            print('koskesh mage ini k zadi to menu bod?'
            )
            input('Enter any char to return to menu\n')
            os.system('cls')

