# def get_max(*numbers):
#     max=0
#     for num in numbers:
#         if num>max:
#             max=num
#     return max


# nm_bt =get_max(1,6,3,9,2,10)
# print(f"the max number{nm_bt}")

def get_max(*args):
    max=args[0]
    for number in args[1:]:
        if number >max :
            max = number
    return max

print(get_max(1,4,6,74,-4))