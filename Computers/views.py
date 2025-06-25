from django.shortcuts import redirect, render
from .forms import CommentForm, ComputerForm
from .models import Comment, Computer


def computer_list(request):
    all_the_computers_in_my_function_based_view = Computer.objects.all()
    # print('I am in computer_list')
    # print(all_the_computers_in_my_function_based_view)
    context = {'all_the_computers': all_the_computers_in_my_function_based_view}
    return render(request, 'computer_list.html', context)

def computer_detail(request, **kwargs):
    # print(kwargs)
    computer_id = kwargs['pk']
    that_one_computer_in_my_function_based_view = Computer.objects.get(id=computer_id)
    # print(str(computer_id), " :: ", that_one_computer_in_my_function_based_view)
    context = {'that_one_computer': that_one_computer_in_my_function_based_view}

    # Add comment
    if request.method == 'POST':
        form = CommentForm(request.POST)
        form.instance.user = request.user
        form.instance.computer = that_one_computer_in_my_function_based_view
        if form.is_valid():
            form.save()
        else:
            print(form.errors)

    comments = Comment.objects.filter(computer=that_one_computer_in_my_function_based_view)
    context = {'that_one_computer': that_one_computer_in_my_function_based_view,
               'comments_for_that_one_computer': comments,
               'upvotes': that_one_computer_in_my_function_based_view.get_upvotes_count(),
               'downvotes': that_one_computer_in_my_function_based_view.get_downvotes_count(),
               'comment_form': CommentForm}

    return render(request, 'computer_detail.html', context)

def vote(request, pk: str, up_or_down: str):
    computer = Computer.objects.get(id=int(pk))
    user = request.user
    computer.vote(user, up_or_down)
    return redirect('computer_detail', pk=pk)

def computer_create(request):
    if request.method == 'POST':
        # print("I am in POST")
        form_in_my_function_based_view = ComputerForm(request.POST)
        form_in_my_function_based_view.instance.user = request.user
        if form_in_my_function_based_view.is_valid():
            form_in_my_function_based_view.save()
            # print("I saved new computer")
        else:
            pass
            # print(form_in_my_function_based_view.errors)

        return redirect('computer_list')

    else:  # request.method == 'GET'
        # print("I am in GET")
        form_in_my_function_based_view = ComputerForm()
        context = {'form': form_in_my_function_based_view}
        return render(request, 'computer_create.html', context)
