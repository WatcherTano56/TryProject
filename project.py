import sys


def plus(first_number, result):
    return (first_number + result)


def minus(first_number, result):
    return first_number - result


def multie(first_number, result):
    return (first_number * result)


def divide(first_number, result):
    return (first_number / result)


def oper(operation, first_number, result):
    if operation == '+':
        return plus(first_number, result)
    elif operation == '-':
        return minus(result, first_number)
    elif operation == '*':
        return multie(first_number, result)
    elif operation == '/':
        if first_number == 0:
            while first_number == 0:
                print('Введите другое число')
                first_number = float(input())
        return divide(result, first_number)
    elif operation == 'L':
        sys.exit()
    else:
        print('Неизвестная операция. Введите корректную операцию')
        operation = input()
        if operation == 'L':
            Exit()
        return oper(operation, first_number, result)


def Error():
    try:
        error = float(input())
        return error
    except ValueError:
        print('Неверно введено число. Введите новое число')
        return Error()


def Exit():
    sys.exit()


print('Введите число')
result = Error()
flag = True
while True:
    print('Введите операцию, которую хотите провести '
          'с числами. Доступные операции: +, -, *, /. '
          'Для выхода с программы нажмите L'
          )
    operation = input()
    if operation == 'L' or operation == 'l':
        Exit()
    print('Введите следующее число')
    first_number = Error()
    result = oper(operation, first_number, result)
    print(f'Итоговый результат - {result}')
