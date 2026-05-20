import csv

def get_books(filename):
    books = []
    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter='|')
        
        for row in reader:
            if not row or len(row) < 5:
                continue
           
            if row[0].strip().lower() == 'isbn':
                continue
            
            try:
                isbn = row[0].strip()
                title = row[1].strip()
                author = row[2].strip()
                quantity = int(row[3])
                price = float(row[4])
                
                books.append([isbn, title, author, quantity, price])
            except (ValueError, IndexError):
           
                continue
                
    return books

def filtered_books(books, search_term):
    filtered = []
    search_term_lower = search_term.lower()
    
    for book in books:
        isbn, title, author, quantity, price = book
        
      
        if search_term_lower in title.lower():
            combined = f"{title}, {author}"
            filtered.append([isbn, combined, quantity, price])
            
    return filtered

def calculate_total_values(filtered_books_list):
    result = []
    for book in filtered_books_list:
        isbn = book[0]
        quantity = book[2]
        price = book[3]
        total = round(quantity * price, 2)
        result.append((isbn, total))  
        
    return result

if __name__ == "__main__":
    print("Задание 1: Загрузка книг...")
    books = get_books("books.csv")
    print(f"Загружено книг: {len(books)}")
    if books:
        print(f"Первая книга: {books[0]}\n")
    else:
        print("Файл пуст или не содержит данных.\n")
    
    print("Задание 2: Поиск книг с 'python'...")
    filtered = filtered_books(books, "python")
    print(f"Найдено книг: {len(filtered)}")
    for book in filtered:
        print(f"  {book}")
    print()
  
    print("Задание 3: Расчет общей стоимости...")
    totals = calculate_total_values(filtered)
    for isbn, total in totals:
        print(f"  ISBN: {isbn}, Стоимость: {total:.2f}")