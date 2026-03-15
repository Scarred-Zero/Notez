from tastypie.resources import ModelResource
from tastypie.authorization import Authorization
from api.models import Note

class NoteResource(ModelResource):
    class Meta:
        queryset = Note.objects.all()
        authorization = Authorization()
        resource_name = 'note'
        fields = ['title', 'body']