from django.shortcuts import render,redirect, get_object_or_404
from django.db.models import Count
from .models import Photo, Tag, UserPhotoInteraction
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .forms import PhotoUploadForm

@login_required
def upload_photo(request):
    if request.method == 'POST':
        form = PhotoUploadForm(request.POST, request.FILES)
        if form.is_valid():
            photo = form.save(commit=False)
            photo.uploaded_by = request.user
            photo.save()
            form.save_m2m()  # Save many-to-many data (tags)
            return redirect(photo.get_absolute_url())
    else:
        form = PhotoUploadForm()
    
    return render(request, 'gallery/upload_photo.html', {'form': form})

def home(request):
    photos = Photo.objects.all().order_by('-uploaded_at')
    tags = Tag.objects.annotate(num_photos=Count('photo')).order_by('-num_photos')[:10]
    return render(request, 'gallery/home.html', {
        'photos': photos,
        'popular_tags': tags
    })

def photo_detail(request, pk):
    photo = get_object_or_404(Photo, pk=pk)
    return render(request, 'gallery/photo_detail.html', {
        'photo': photo
    })
def photos_by_tag(request, tag_name):
    tag = get_object_or_404(Tag, name=tag_name)
    photos = Photo.objects.filter(tags=tag).order_by('-uploaded_at')
    

    popular_tags = Tag.objects.annotate(num_photos=Count('photo')).order_by('-num_photos')[:10]
    
    return render(request, 'gallery/tag_photos.html', {
        'tag': tag,
        'photos': photos,
        'popular_tags': popular_tags
    })



def photos_by_tag(request, tag_name):
    tag = get_object_or_404(Tag, name=tag_name)
    photos = Photo.objects.filter(tags=tag).order_by('-uploaded_at')
    return render(request, 'gallery/tag_photos.html', {
        'tag': tag,
        'photos': photos
    })

@login_required
def like_photo(request, photo_id):
    photo = get_object_or_404(Photo, pk=photo_id)
    interaction, created = UserPhotoInteraction.objects.get_or_create(
        user=request.user,
        photo=photo
    )
    
    if interaction.disliked:
        interaction.disliked = False
        interaction.liked = True
    else:
        interaction.liked = not interaction.liked
    interaction.save()
    
    return JsonResponse({
        'liked': interaction.liked,
        'disliked': interaction.disliked,
        'likes_count': photo.userphotointeraction_set.filter(liked=True).count(),
        'dislikes_count': photo.userphotointeraction_set.filter(disliked=True).count()
    })

@login_required
def dislike_photo(request, photo_id):
    photo = get_object_or_404(Photo, pk=photo_id)
    interaction, created = UserPhotoInteraction.objects.get_or_create(
        user=request.user,
        photo=photo
    )
    
    if interaction.liked:
        interaction.liked = False
        interaction.disliked = True
    else:
        interaction.disliked = not interaction.disliked
    interaction.save()
    
    return JsonResponse({
        'liked': interaction.liked,
        'disliked': interaction.disliked,
        'likes_count': photo.userphotointeraction_set.filter(liked=True).count(),
        'dislikes_count': photo.userphotointeraction_set.filter(disliked=True).count()
    })
def photos_by_tag(request, tag_name):
    tag = get_object_or_404(Tag, name=tag_name)
    photos = Photo.objects.filter(tags=tag).order_by('-uploaded_at')
    return render(request, 'gallery/tag_photos.html', {
        'tag': tag,
        'photos': photos
    })