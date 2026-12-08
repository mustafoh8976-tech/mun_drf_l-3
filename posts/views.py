from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.decorators import login_required
from .models import Post
from .serializers import PostSerializer


@api_view(['POST'])
@login_required
def post_create_api_view(request):
    title = request.data.get('title')
    post = Post.objects.create(title=title)
    serializer = PostSerializer(post)
    return Response(serializer.data)


@api_view(['GET'])
@login_required
def post_list_siz_view(request):
    posts = Post.objects.all()
    serializer = PostSerializer(posts, many=True)
    return Response(serializer.data)



@api_view(['PATCH','PUT'])
@login_required
def post_update_api_view(request, pk):
    post = Post.objects.get(pk=pk)
    serializer = PostSerializer(post, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response({'error':'не  получилось обнавить ваш пост'})



@api_view(['DELETE'])
@login_required
def post_delete_api_view(request,pk):
    post = Post.objects.get(pk=pk)
    post.delete()
    return Response({'message': 'ваш пост удален'})


