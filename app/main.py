from fastapi import FastAPI

app = FastAPI()

products = [
     {"id":3,"name":"laptap","price":23400},
    {"id":4,"name":"mobile","price":400}
]

@app.get("/")
def home():
    return {"message":"welcome to shopEsay"}

@app.get("/products")
def get_product():
    return products

@app.get("/product/{id}")
def get_product_by_id(id:int):
    for produ in products:
        if(produ["id"] ==id):
           return produ
        else:
           return "product not found"

@app.get("/search")
def search_product(search_name:str):
    for pro in products:
        if(pro["name"] == search_name):
            return pro
        else:
            return {"message": "search not found"}