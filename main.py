from fastapi import FastAPI,Depends
from models import Product
from database import SessionLocal,engine
import database_model
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware #to allow cross origin requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  #frontend server
    allow_methods=["*"] , #allow all methods get post put delete
    )

database_model.Base.metadata.create_all(bind = engine)

@app.get("/")
def greet():
    return "Hello, World!"

#products = [
 #   Product(id=1, name="Laptop", price=999.99, description="A high-performance laptop", quantity=10),
    Product(id=2, name="Smartphone", price=599.99, description="Latest model smartphone", quantity=25),
    Product(id=3, name="Headphones", price=199.99, description="Noise-cancelling headphones", quantity=50),
    Product(id=4, name="Monitor", price=299.99, description="24-inch HD monitor", quantity=15),
    Product(id=5, name="Keyboard", price=49.99, description="Mechanical keyboard", quantity=40)
#]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close() 

def init_db():
    db = SessionLocal()
    count = db.query(database_model.Product).count
    if count == 0: 
        for product in products:
            db.add(database_model.Product(**product.model_dump()))  #turning the python product to sql reading prouct then the sql can read the data
    db.commit()

init_db()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_model.Product).all()
    return db_products

@app.get("/products/{id}")
def get_product_by_id(id: int,db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        return db_product
    return "Product not found"

@app.post("/products")
def add_product(product: Product,db: Session = Depends(get_db)):
    db.add(database_model.Product(**product.model_dump()))
    db.commit() #this is neccasary to save the data into the database
    return "Product added successfully"

@app.put("/products/{id}")
def update_product(id: int, product: Product,db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.price =  product.price
        db_product.description = product.description
        db_product.quantity = product.quantity
        db.commit()
        return "Product updated"
    else:
        return "Product Update Failed"
        
@app.delete("/products/{id}")
def delete_product(id:int,db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product Removed Successfully"
    else:
        return "Product not found"