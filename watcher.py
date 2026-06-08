from __future__ import annotations
from abc import ABC, abstractmethod
from random import randrange
from typing import List


class Subject(ABC):
    @abstractmethod
    def attach(self, observer: Observer):
        pass

    @abstractmethod
    def detach(self, observer: Observer):
        pass

    @abstractmethod
    def notify(self):
        pass

class BelarusNews(Subject):
    _state: int = None
    _observers: List[Observer] = []

    def attach(self, observer: Observer):
        print("BelarusNews: Прикреплен наблюдатель.")
        self._observers.append(observer)

    def detach(self, observer: Observer):
        self._observers.remove(observer)

    def notify(self):
        print("BelarusNews: Уведомление наблюдателей...")
        for observer in self._observers:
            observer.update(self)

    def breaking_news(self):
        print("\nBelarusNews: Появилась важная новость!")
        self._state = randrange(0, 10)
        print(f"BelarusNews: Важность новости: {self._state}")
        self.notify()

class Observer(ABC):
    @abstractmethod
    def update(self, subject: Subject):
        pass

class First(Observer):
    def update(self, subject: Subject):
        if subject._state < 3:
            print("Первый Информационный: Транслируем новости немедленно")

class MIR(Observer):
    def update(self, subject: Subject):
        if subject._state == 0 or subject._state >= 2:
            print("MIR: Объявляем новости в эфире")

def main():
    subject = BelarusNews()
    observer_a = First()
    subject.attach(observer_a)
    observer_b = MIR()
    subject.attach(observer_b)
    subject.breaking_news()
    subject.breaking_news()
    subject.detach(observer_a)
    subject.breaking_news()

if __name__ == "__main__":
    main()