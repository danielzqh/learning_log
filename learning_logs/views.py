from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import Http404

from .models import Topic, Entry
from .forms import TopicForm, EntryForm

# Create your views here.
def index(request):
    """learning log main page"""
    return render(request, 'learning_logs/index.html')

@login_required
def topics(request):
    """display all the topics"""
    topics = Topic.objects.order_by('date_added')
    # topics = Topic.objects.filter(owner=request.user).order_by('date_added')
    context = {'topics': topics}
    return render(request, 'learning_logs/topics.html', context)

@login_required
def topic(request, topic_id):
    """display topic details"""
    topic = Topic.objects.get(id=topic_id)
    # verify the topic belongs to the current user
    #if topic.owner != request.user:
    #    raise Http404

    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.html', context)

@login_required
def new_topic(request):
    """create a new topic"""
    if request.method != 'POST':
        # not yet submit data: create a new form
        form = TopicForm()
    else:
        # post submit data, deal with the data
        form = TopicForm(data=request.POST)
        if form.is_valid():
            new_topic = form.save(commit=False)
            new_topic.owner = request.user
            new_topic.save()
            # form.save()
            return redirect('learning_logs:topics')

    # display empty form or point the data invalid
    context = {'form': form}
    return render(request, 'learning_logs/new_topic.html', context)

@login_required
def new_entry(request, topic_id):
    """add new entry in the topic"""
    topic = Topic.objects.get(id=topic_id)
    if request.method != 'POST':
        # no data: create an empty form
        form = EntryForm()
    else:
        # POST the submit data, deal with the data
        form = EntryForm(data=request.POST)
        if form.is_valid():
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()
            return redirect('learning_logs:topic', topic_id=topic_id)

    # display empty form or invalid form
    context = {'topic': topic, 'form': form}
    return render(request, 'learning_logs/new_entry.html', context)

@login_required
def edit_entry(request, entry_id):
    """edit an entry in the topic"""
    entry = Entry.objects.get(id=entry_id)
    topic = entry.topic
    if topic.owner != request.user:
        raise Http404

    if request.method != 'POST':
        # first request use current entry fill the form
        form = EntryForm(instance=entry)
    else:
        # POST the data and deal with the data
        form = EntryForm(instance=entry, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('learning_logs:topic', topic_id=topic.id)

    context = {'entry': entry, 'topic': topic, 'form': form}
    return render(request, 'learning_logs/edit_entry.html', context)