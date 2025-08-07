from config import USER_LIMIT_CONTEXT

def is_limited_context(user):
    if user.context_capacity and user.context_capacity >= USER_LIMIT_CONTEXT:
        while user.context_capacity >= USER_LIMIT_CONTEXT:
            if user.context[0]['role'] == 'user':
                user.context_capacity -= len(user.context[0]['text'])
                user.request_count -= 1
                user.context = user.context[1:]
            else:
                user.context = user.context[1:]