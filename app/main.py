from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

products = [
     {"id":1,"name":"dress","price":2653400},
     {"id":2,"name":"laptop","price":23400},
     {"id":3,"name":"car","price":2653400},
     {"id":4,"name":"mobile","price":23400}
    
]

class Product(BaseModel):
    id: int
    name: str
    price: float

@app.post("/products")
def create_product(product:Product):
    products.append(product.model_dump())
    return product

@app.put("/products/{id}")
def update_product(id: int, product : Product):
    print("testt",id, product)
    for item in products:
        if item["id"]==id:
           index = products.index(item)
           products[index] = product.model_dump()
           return product
    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


@app.delete("/products/{id}")
def delete_product(id:int):
    for item in products:
        if item["id"] == id:
            products.remove(item)
            return {"message" : "Product Deleted"}
    
    raise HTTPException(status_code=404,detail="Product not found")

@app.get("/")
def home():
    return {"message":"welcome to shopEsay"}

@app.get("/products")
def get_products():
    if  products:
        return products
    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )

@app.get("/product/{id}")
def get_product_by_id(id:int):
    for items in products:
       if(items["id"] ==id):
           return items
    raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

@app.get("/search")
def search_product(search_name:str):
    for pro in products:
        if(pro["name"] == search_name):
            return pro
        else:
            return {"message": "search not found"}