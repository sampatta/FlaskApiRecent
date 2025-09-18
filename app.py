from flask import Flask
from flask import request
from db import items, stores
app = Flask(__name__)

# stores = [
#    {
#         "name":"My Store",
#         "items":[
#         {
#             "name":"chair",
#             "price" : True
#         }
#         ]
#     }
# ]
 
@app.get("/store")
def get_stores():
    return {"stores": stores}

@app.post("/store")
def create_store():
    request_data = request.get_json()
    new_store = {"name":request_data["name"], "items": []}
    stores.append(new_store)
    return new_store,201

@app.post("/store/<string:name>/item")
def create_item(name):
    requested_data = request.get_json()
    for store in stores:
        if store["name"] == name:
            new_item = {"name":requested_data["name"],"price":requested_data["price"]}
            store["items"].append(new_item)
            return new_item ,201
    return {"message": "store not found"}, 404


@app.get("/store/<string:name>")
def get_store(name):
    for store in stores:
        if store["name"] == name:
            return store
    return {"message":"store not found"}, 404

@app.get("/store/<string:name>/item")
def get_item_in_store(name):
    for store in stores:
        if store["name"] == name:
            return {"items": store["items"]}
    return {"message":"store not found"}, 404