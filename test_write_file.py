from functions.write_file import write_file

def main():
        
                print(write_file("calculator", "main.txt", "Hello"))
                print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
                print(write_file("calculator", "pkg2/morelorem.txt", "This directory didnt exist"))

                print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
        
main()