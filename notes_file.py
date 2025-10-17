# Add notes
def add_notes():
    note = input('Add a note: ')
    file = open("notes.txt", "a")
    file.write(note +'\n')
    print('Note successfully added')

# View notes
def view_notes():
    file = open("notes.txt")
    print(file.read())
    file.close()

# Delete notes
def del_notes():
    file = open("notes.txt", "w")
    print(file.write(""))
    print('Notes successfully cleared')

# Main
print('Hello')
username = input('Input username please: ').upper()
print(f'{username} PERSONAL NOTES')

while True:
    print('1. ADD NOTES')
    print('2. VIEW NOTES')
    print('3. CLEAR NOTES')
    print('4. EXIT')
    start = input('Enter option 1, 2, 3 or 4: ')
    if start == '1':
        add_notes()
    elif start == '2':
        view_notes()
    elif start == '3':
        del_notes()
    elif start == '4':
        print('Goodbye!  ')
        break
    else:
        print('Enter valid option')