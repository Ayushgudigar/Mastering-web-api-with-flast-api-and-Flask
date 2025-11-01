from fastapi import FastAPI,Depends
from models import product
from database import SessionLocal
import database_model
from database import engine
from sqlalchemy.orm import Session
app=FastAPI()

database_model.Base.metadata.create_all(bind=engine)


@app.get("/")
def greet():
   return {"message":"Hello, welcome to FastAPI!"}

PRODUCTS=[
    product(id=1,name="Laptop",description="Budget laptop",price=1000,quantity=5),
    product(id=2,name="Smartphone",description="Mid-range smartphone",price=500,quantity=10),
    product(id=3,name="Tablet",description="High-end tablet",price=800,quantity=3),
    product(id=4,name="Headphones",description="Noise-cancelling headphones",price=150,quantity=20)
]


def get_db():
   db=SessionLocal()
   try:
      yield db
   finally:
      db.close()

def init_db():
   db=SessionLocal()

   count = db.query(database_model.Product).count()
   if count == 0:
      for prod in PRODUCTS:
         db.add(database_model.Product(id=prod.id,name=prod.name,description=prod.description,price=prod.price,quantity=prod.quantity))
      db.commit()
   db.close()

   

init_db()


@app.get("/products")
def get_all_products(db:Session=Depends(get_db)):
   #db connection
   db_products=db.query(database_model.Product).all()
   
   #query
   db.query()
   return PRODUCTS

@app.get("/product/{id}")
def get_productBy_id(id:int,db:Session=Depends(get_db)):
   db_product=db.query(database_model.Product).filter(database_model.Product.id==id).first()
   if db_product:
      return db_product
      
   return {"message":"Product not found"}   


@app.post("/product")      
def add_product(product:product,db:Session=Depends(get_db)):
   db_product=database_model.Product(id=product.id,name=product.name,description=product.description,price=product.price,quantity=product.quantity)
   db.add(db_product)
   db.commit()

@app.put("/product")
def update_product(id:int,updated_product:product,db:Session=Depends(get_db)):
   db_product=db.query(database_model.Product).filter(database_model.Product.id==id).first()
   if db_product:
      db_product.name=updated_product.name
      db_product.description=updated_product.description
      db_product.price=updated_product.price
      db_product.quantity=updated_product.quantity
      db.commit()
      return {"message":"Product updated successfully"}
   return {"message":"Product not found"}

@app.delete("/product")
def delete_product(id:int,deleted_product:product,db:Session=Depends(get_db)):
   db_delete_product=db.query(database_model.Product).filter(database_model.Product.id==id).first()
   if db_delete_product:
      db.delete(db_delete_product)
      db.commit()
      return {"message":"Product deleted successfully"}
   return {"message":"Product not found"}
