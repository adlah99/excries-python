"""without *args and **kwargs"""
# def calculate(data,mean=True,median=True):
#     reslut = {}
#     if mean:
#         reslut['mean']= sum(data)/len(data)
#     if median:
#         sorted_data = sorted(data)
#         mid = len(sorted_data)//2
#         reslut['median'] = (sorted_data[mid]+ sorted_data[~mid])/2
#     return reslut
# data = [1,2,3,4,5,9]
# print(calculate(data))
# data = [1,7,9,4,5]

# sorted_data = sorted(data,key=list(filter(lambda a:a%2==0,data)),reverse=True)
# print(sorted_data)
# sorted_data = sorted(data)
# mid = len(sorted_data) // 2
# print(sorted_data[~mid])
"""with *args"""
# def calculate(data,*metrics):
#     reslut = {}
#     for metric in metrics:
#         if metric == 'mean':
#             reslut['mean']=sum(data)/len(data)
#         elif metric == 'median':
#             sorted_data =sorted(data)
#             mid = len(sorted_data)//2
#             reslut['median']= (sorted_data[mid]+sorted_data[~mid])/2
#     return reslut
# data = [1,2,3,4,5,9]
# print(calculate(data,'mean','median'))
99


