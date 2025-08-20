def read_and_modify_file():
    filename = input('Enter the name of the file to read: ')

    try:
        with open(filename, 'r') as myfile:
            content = myfile.read()
            print('\nOriginal File Content:')
            print(content)

            modified_content = content.upper()

        new_filename = 'modified_' + filename

        with open(new_filename, 'w') as outfile:
            outfile.write(modified_content)
            print(f'\n Modified content written to {new_filename}')

    except FileNotFoundError:
        print(f'Error: File "{filename}" not found.')
    except IOError:
        print(f'Error: Could not read or write to the file.')
    except Exception as e:
        print(f'Unexpected error: {e}')

read_and_modify_file()
