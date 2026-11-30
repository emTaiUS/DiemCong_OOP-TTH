from collections import deque

def simulate_stack_queue(operations):
    stack = []
    queue= deque()
    stack_res =[]
    queue_res =[]

    for i in operations:
        if(len(i)==1):
            if(len(stack)!=0):
                stack_res.append(stack.pop())
            else :
                stack_res.append(None)
            if(len(queue)!=0):
                queue_res.append(queue.popleft())
            else :
                queue_res.append(None)
        else :
            stack.append(i[1])
            queue.append(i[1])

    return (stack_res,queue_res)

print(simulate_stack_queue([('pop',), ('push', 10), ('push', 20), ('pop',), ('pop',), ('pop',)]))