#with open ('text.txt', 'w', encoding='utf-8') as file: file.write('Ghbdtn, afqk!')
#with open ('text.txt', 'r', encoding='utf-8') as file: content=file.read()
#print (content)



# with open('numbers.txt', 'w', encoding='utf-8') as file:
#     for number in range(1, 11):
#         file.write(f"{number}\n")
# total_sum = 0
# with open('numbers.txt', 'r', encoding='utf-8') as file:
#     for line in file:
#         total_sum += int(line.strip())
# print(f"Сумма чисел от 1 до 10: {total_sum}")



# num_lines = int(input("Введите количество строк для записи в файл: "))
# with open('user_text.txt', 'w', encoding='utf-8') as file:
#     for _ in range(num_lines):
#         line = input("Введите строку: ")
#         file.write(line + '\n')
# print("\nСтроки с более чем 5 символами:")
# with open('user_text.txt', 'r', encoding='utf-8') as file:
#     for line in file:
#         if len(line.strip()) > 5:
#             print(line.strip())



# try:
#     with open('data.txt', 'r', encoding='utf-8') as file:
#         lines = file.readlines()
#         line_count = len(lines)
#         print(f"Количество строк в файле: {line_count}")
# except FileNotFoundError:
#     print("Файл 'data.txt' не найден.")
# except Exception as e:
#     print(f"Произошла ошибка: {e}")



# try:
#     with open('data_oem.txt', 'r', encoding='utf-8') as file:
#         content = file.read()
#         words = content.split()
#         word_count = len(words)
#         print(f"Количество слов в файле: {word_count}")
# except FileNotFoundError:
#     print("Файл 'data_oem.txt' не найден.")
# except Exception as e:
#     print(f"Произошла ошибка: {e}")



# file_name = 'log.txt'
# lines_to_add = [
#     "Первая строка текста.\n",
#     "Вторая строка текста.\n",
#     "Третья строка текста.\n"
# ]
# with open(file_name, 'a', encoding='utf-8') as file:
#     file.writelines(lines_to_add)
# print(f"Добавлены новые строки в файл {file_name}.")



# file_name = 'numbers.txt'
# try:
#     with open(file_name, 'r', encoding='utf-8') as file:
#         line = file.readline().strip()
#         numbers = list(map(float, line.split()))
#         max_number = max(numbers)
#         min_number = min(numbers)
#         print(f"Максимальное число: {max_number}")
#         print(f"Минимальное число: {min_number}")
# except FileNotFoundError:
#     print(f"Файл '{file_name}' не найден.")
# except ValueError:
#     print("Ошибка: убедитесь, что файл содержит только числа, разделенные пробелами.")



# source_file_name = 'source_file.txt'  
# destination_file_name = 'destination_file.txt'  
# try:
#     with open(source_file_name, 'r', encoding='utf-8') as source_file:
#         content = source_file.read()
#     with open(destination_file_name, 'w', encoding='utf-8') as destination_file:
#         destination_file.write(content)
#     print(f"Содержимое файла '{source_file_name}' успешно скопировано в '{destination_file_name}'.")
# except FileNotFoundError:
#     print(f"Файл '{source_file_name}' не найден.")
# except IOError as e:
#     print(f"Произошла ошибка при работе с файлами: {e}")



