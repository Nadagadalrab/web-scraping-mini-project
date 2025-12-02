import httpx
from selectolax.parser import HTMLParser
from bs4 import BeautifulSoup
import lxml

url = 'https://books.toscrape.com/catalogue/category/books/mystery_3/index.html'

headers = {"User-Agent" : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36'}
resp = httpx.get(url, headers=headers)
html_text = resp.text
soup = BeautifulSoup(html_text, 'lxml')
books = soup.find_all('article', class_ ="product_pod")
print("Mystery Books with 4 or more stars: ")
for book in books:
    title = book.h3.a['title']
    price = book.find('div', class_ = 'product_price').p.text
    in_or_out = book.find('div', class_ = 'product_price').find('p', class_ = 'instock availability' ).i['class']
    if 'Four' in book.p['class'] or 'Five' in book.p['class']:
        print(f"Book Title: {title}")
        print(f"Price {price}")
        if in_or_out == ['icon-ok']:
            with open(f'Mystery Books/{title}.txt', 'w') as f:
                f.write(f"Book Title: {title}\n")
                f.write(f"Price: {price}\n")
                f.write("Availability: In Stock\n")
            print("Availability: In Stock")  
        else:
            print("Availability: Out Of Stock")
    





