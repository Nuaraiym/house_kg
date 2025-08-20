from .models import Property,Review
from modeltranslation.translator import TranslationOptions,register

@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('title','description','documents')

@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('property','comment')
