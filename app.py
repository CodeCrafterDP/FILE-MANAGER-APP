import os

def create_file(filename):
    try:
        with open(filename, 'x') as f:
            print(f"file name {filename}: Created successfully!")
    except FileExistsError:
        print(F"file name {filename}: Already exists!")


    except Exception as E:
        print('An error occurred!')


def view_all_files():
    files = os. listdir()
    if not files:
        print('No file found!')
    else:
        print('Files in directory!')
        for file in files:
            print(file)



def delete_file(filename):
    try:
        os.remove(filename)
        print(f'{filename} has been deleted successfully!')
    except FileNotFoundError :
        print('file not found')

    except Exception as e:
        print('An error occurred!')



def read_file(filename):
    try:
        with open('sample.txt', 'r') as f:
            content = f.read()
            print(f"content of '{filename}' :\n{content}")



    except FileNotFoundError:
        print(f"{filename} does not exist!")


    except Exception as e:
        print('An error occurred!')




def edit_file(filename):
    try:
        with open ('sample.txt', 'a') as f:
            content = input('Enter the data to add=')
            f.write(content + "\n")
            print('content added to {filename} successfully!')



    except FileNotFoundError:
        print(f"{filename} does not exist!")


    except Exception as e:
        print('An error occurred!')



def main():
    while True:
        print('FILE MANAGEMENT APP')
        print('1.create a file')
        print('2.view all files')
        print('3.delete a file')
        print('4.read a file')
        print('5.edit a file')
        print('6.exit')

        choice = input('Enter your choice(1-6)= ')
        if choice == '1':
            filename = input('Enter the file name to create=')
            create_file(filename)

        elif choice == '2':
            view_all_files()

        elif choice == '3':
            filename = input('Enter the file name to delete=')
            delete_file(filename)

        elif choice == '4':
            filename = input('Enter the file name to read=')
            read_file(filename)

        elif choice == '5':
            filename = input('Enter the file name to edit=')
            edit_file(filename)

        elif choice == '6':
            print('Exiting the app..Goodbye!')
            break

        else:
            print('Invalid choice! Please enter a number between 1 and 6.')



if __name__ == "__main__":
    main()