from fastapi import FastAPI
from models import Product


app= FastAPI()

products = [
    Product(1, "phone", "budget phone" , 99 , 10),
     Product(2, "phone", "budget phone" , 129 , 60),
      Product(3, "phone", "budget phone" , 98 , 40)
]

@app.get('/') 
def greet():
    return ("Welcome to Telesco Trac")

@app.get('/products')
def get_all_products():
    return products



