from fastapi import FastAPI
import uvicorn
from house_kg.api import auth,property,image,review, predict
from house_kg.api.auth import auth_router
from starlette.middleware.sessions import SessionMiddleware
from house_kg.db.config import SECRET_KEY

store_app = FastAPI()
store_app.include_router(auth_router)
store_app.include_router(property.property_router)
store_app.include_router(image.image_router)
store_app.include_router(review.review_router)
store_app.include_router(predict.predict_router)

store_app.add_middleware(SessionMiddleware,secret_key=SECRET_KEY)

if __name__ == '__main__':
    uvicorn.run(store_app,host='127.0.0.1',port=8000)