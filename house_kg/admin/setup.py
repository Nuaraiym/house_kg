from .views import UserProfileAdmin,PropertyAdmin,ImageAdmin,ReviewAdmin
from fastapi import FastAPI
from sqladmin import Admin
from house_kg.db.database import engine



def setup_admin(store_app: FastAPI):

    admin = Admin(store_app, engine)

    admin.add_view(UserProfileAdmin)
    admin.add_view(PropertyAdmin)
    admin.add_view(ImageAdmin)
    admin.add_view(ReviewAdmin)
