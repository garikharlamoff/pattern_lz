import factory
import facade
import watcher

def main():
    ch = int(input('Паттерны:\n\n1 - Фабричный метод\n2 - Фасад\n3 - Наблюдатель\n\nНомер паттерна: '))
    print()
    match ch:
        case 1:
            factory.main()
        case 2:
            facade.main()
        case 3:
            watcher.main()
        case _:
            print('Функция не найдена')

if __name__ =="__main__":
    main()
