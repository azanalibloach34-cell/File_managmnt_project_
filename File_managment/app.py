import os

def create_file(filename):
    try: 
        with open(filename,"x") as f:
            print(f"file Name {filename}:created successfully")
    except FileExistsError:
        print(f"file name {filename} already exists") 
    except Exception as E:
        print("Error ocurred") 
def view_all_files():
    files=os.listdir() 
    if not files:
        print("no file found") 
    else:
        print("files in directry")
        for file in files:
            print(file) 
def delete_files(filename):
    try:
        os.remove(filename)
        print(f"{filename} has been deleted successfully!")
    except FileNotFoundError:
        print("file not found")
    except Exception as e:
        print("An error occured")
def read_file(filename):
    try:
        with open('sample.txt','r') as f:
            content=f.read()
            print(f"content of{filename}:\n{content}")
    except FileNotFoundError:
        print(f"{filename} doesnot exsist")
    except Exception as e:
        print("An Error occured!")
        
def edit_file(filename):
    try:
        with open("sample.txt","a") as f:
            content=input("Enter the data to add= ")
            f.write(content+"\n")
            print(f"content added to{filename} successfully")
    except FileNotFoundError:
        print(f"{filename} doesnot exsist")
    except Exception as e:
        print("An Error occured!")        
        
def main():
    while True:
        print("File_Management_App")
        print("1:create file")
        print("2:view   file")
        print("3:delete file")
        print("4:read   file")
        print("5:Edit   file")
        print("6:exit")
        choice=input("enter the choice (1-6):")
        if choice=="1":
            filename=input("enter the file name")
            create_file(filename)
        elif choice=="2":
            view_all_files()
        elif choice=="3":
            filename=input("Enter the filename you want to delete:")
            delete_files(filename)
        elif choice =="4":
            filename=input('enter the filename:')
            read_file(filename)
        elif choice=="5":
            filename=input("Enter the file name to edit= ")
            edit_file(filename)
        elif choice=="6":
            print("closing the app.....")
        else:
            print("Invalid syntax")
        
if __name__=="__main__":
    main()