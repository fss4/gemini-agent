from functions.write_to_files import write_file

print('-'*100)
print(write_file("calculator","lorem.txt","wait, this isn't lorem ipsum"))
print('-'*100)
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print('-'*100)
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
print('-'*100)
