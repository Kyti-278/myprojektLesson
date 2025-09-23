text = input("Введите текст:")
space = text.find(" ")
if space !=-1:
    leng = space
else:
    leng = len(text)
print ("Длина текста до первого пробела:", leng)
#///////////////////////////////////// задача 2/////////////////////////
text = input("Введите текст:")
semicolon = text.find(";")
if semicolon !=-1:
    leng = semicolon
else:
    leng = len(text)
print ("Длина текста до первого пробела:", leng)
#//////////////////////////////////////////////////////////////задача 3 
text = input("Введите текст")
sep = input("Введите разделитель слов")
words = text.split(sep)
Shop = min(words,key=len)
print("самое короткое слов ", Shop)
#////////////////////////////////////// задача 4
text = input("Введите текст: ")
poisk = input("Ведите слова для поиска: ")
if poisk in text.split():
    print(f"Слово '{poisk}' найдено в строке")
else:
    print(f"Слово '{poisk}' не найдено")
#///////////////////////////////////////////////////////////// задача 5
text = input("Введите текст: ")
wor=len(text.split())
print("количества слов", wor)