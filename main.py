'''cs2 = ['S1mple', 'Zywoo', 'Monesy', 'Donk']
cs2_iter = iter(cs2)
print(next(cs2_iter))
print(next(cs2_iter))
print(next(cs2_iter))
print(next(cs2_iter))

class F:
    def __iter__(self):
        self.a=20
        return self
    def __next__(self):
        self.a+=0.1
        return self.a
f = F()

f.__iter__()
for i in range(5000):
    print(next(f))
'''
'''def raise_sqare(number):
    i=1
    while True:
        number = number*150
        i+=2
        yield number
r=raise_sqare(9)

for i in r:
    print(i)'''

def raise123(number):
    i=2
    for m in range(50):
        number = number +2
        i+=2
        yield number
r2=raise123(0)
for i in r2:
    print(i)

