x = 24

def show():
    x = 14
    print(x)

show()
print(x)
# внутри функции show() используется локальная переменная x = 14
# она создаётся только тогда когда мы вызываем функцию и удаляется после её завершения
# вне функции у нас используется глобальная переменная x = 24
# локальная переменная не изменила не изменила внешнюю функцию


def total(*args):
    return (sum(args))

print(total(14,15,16))



def person(**kwargs):
    name = kwargs.get('name', 'Гость')
    age = kwargs.get('age', '0')
    return name, age

print(person(name="Денис", age=20))


def increase(x):
    return x + 4

def apply(func, value):
    return func(value)

print(apply(increase, 3))



def countdown(n):
    if n == 0:
        return
    print(n)
    countdown(n-1)

countdown(3)