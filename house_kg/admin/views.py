from house_kg.db.models import UserProfile,Property,Image,Review

from sqladmin import Admin, ModelView


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name,UserProfile.last_name]


class PropertyAdmin(ModelView,model=Property):
    column_list = [Property.user_id,Property.token]

class ImageAdmin(ModelView,model=Image):
    column_list = [Image.image_id,Image.imaage_name]


class ReviewAdmin(ModelView,model=Review):
    column_list = [Review.review_id,Review.author]

