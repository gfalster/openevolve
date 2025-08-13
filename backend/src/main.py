from fastapi import FastAPI

app = FastAPI(
    title="Flow Contacts API",
    description="A simple API for managing contacts.",
    version="1.0.0",
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Flow Contacts API"}

@app.get("/contacts")
def get_contacts():
    return [{"id": 1, "name": "John Doe", "email": "john.doe@example.com"}]

# To generate the openapi.json file, run the following command in your terminal:
# uvicorn backend.src.main:app --reload
# Then, you can find the generated openapi.json at http://127.0.0.1:8000/openapi.json
# Or, you can run the following python script to generate it:
#
# import json
# from fastapi.openapi.utils import get_openapi
# from backend.src.main import app
#
# with open("openapi.json", "w") as f:
#     json.dump(
#         get_openapi(
#             title=app.title,
#             version=app.version,
#             openapi_version=app.openapi_version,
#             description=app.description,
#             routes=app.routes,
#         ),
#         f,
#     )

from mangum import Mangum

handler = Mangum(app)
