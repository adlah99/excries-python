import pickle
employee1 ={'name': 'ahmed','age': 26,'dept': 'production','salary':4000}
employee2 ={'name':'ali','age': 25,'dept':'sales','salary':3000}

# with open('employees.dat','wb')as t_emp:
#     pickle.dump(employee1,t_emp)
#     pickle.dump(employee2,t_emp)

with open('employees.dat','rb')as t_emp:
    e1=pickle.load(t_emp,)
    print(e1)
# from collections import deque
