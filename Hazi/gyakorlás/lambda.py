import datetime

r = lambda x: x + 10
print(r(20))


s = lambda x: x * 3
print(s(3))


People = [('English', 88), ('Science', 90), ('Maths', 97), ('Social sciences', 82)]
# print(People)
People.sort(key=lambda x: x[1])
print(People)


models = [{'make': 'Nokia', 'model': 216, 'color': 'Black'}, {'make': 'Mi Max', 'model': '2', 'color': 'Gold'}, {'make': 'Samsung', 'model': 7, 'color': 'Blue'}]
models.sort(key=lambda x: x['make'])
print(models)


nums = [1,2,3,4,5,6,7,8,9,10]
even_nums = list(filter(lambda x: x % 2 == 0,nums))
odd_nums = list(filter(lambda x: x % 2 == 1, nums))
print(even_nums)
print(odd_nums)


nums2 = [1,2,3,4,5,6,7,8,9,10]

nums2_square = list(map(lambda x: x ** 2, nums2))
nums2_cube = list(map(lambda x: x ** 3, nums2))
print(nums2_square)
print(nums2_cube)


start_with = lambda x: True if x.startswith("p") else False
print(start_with("python"))
print(start_with("java"))


now = datetime.datetime.now()
print(now)
year = lambda x: x.year
month = lambda x: x.month
day = lambda x: x.day
t = lambda x: x.time()
print(t(now))


is_num = lambda q: q.replace('.', '', 1).isdigit()
is_num1 = lambda a: is_num(a[1:]) if a[0] == '-' else is_num(a)
print(is_num1("dasdad"))
print(is_num1("3.21321"))
print(is_num1("-432.321312"))
print(is_num1("A3123"))
print(is_num1("Szex"))


fib = lambda x: x if x < 2 else (fib(x-1) + fib(x-2))
print(fib(9))


array_nums1 = [1, 2, 3, 5, 7, 8, 9, 10]
array_nums2 = [1, 2, 4, 8, 9]
result = list(filter(lambda x: x in array_nums1,array_nums2))
print(result)