from fastapi import FastAPI, HTTPException

app = FastAPI()

products = [
     {"id":2,"name":"car","price":2653400},
     {"id":3,"name":"laptop","price":23400},
     {"id":4,"name":"mobile","price":400}
]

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