import types

# Задание 1: Итератор для одного уровня вложенности
class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.outer_index = 0
        self.inner_index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.outer_index < len(self.list_of_list):
            current_list = self.list_of_list[self.outer_index]
            
            if self.inner_index < len(current_list):
                item = current_list[self.inner_index]
                self.inner_index += 1
                return item
            else:
                self.outer_index += 1
                self.inner_index = 0
        
        raise StopIteration


# Задание 2: Генератор для одного уровня вложенности
def flat_generator(list_of_lists):
    for sublist in list_of_lists:
        for item in sublist:
            yield item


# Задание 3*: Итератор для любой вложенности
class FlatIteratorDeep:

    def __init__(self, list_of_list):
        self.stack = [iter(list_of_list)]

    def __iter__(self):
        return self
    
    def __next__(self):
        while self.stack:
            try:
                item = next(self.stack[-1])
                if isinstance(item, list):
                    self.stack.append(iter(item))
                else:
                    return item
            except StopIteration:
                self.stack.pop()
        
        raise StopIteration


# Задание 4*: Генератор для любой вложенности
def flat_generator_deep(list_of_list):
    for item in list_of_list:
        if isinstance(item, list):
            yield from flat_generator_deep(item)
        else:
            yield item


# Тесты
def test_1():
    print("Задание 1: Итератор для одного уровня вложенности")
    
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    
    print("✓ Тест 1 пройден успешно")
    print("Результат:", list(FlatIterator(list_of_lists_1)))
    print()


def test_2():
    print("Задание 2: Генератор для одного уровня вложенности")
    
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)
    
    print("✓ Тест 2 пройден успешно")
    print("Результат:", list(flat_generator(list_of_lists_1)))
    print()


def test_3():
    print("Задание 3*: Итератор для любой вложенности")
    
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIteratorDeep(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIteratorDeep(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    
    print("✓ Тест 3 пройден успешно")
    print("Результат:", list(FlatIteratorDeep(list_of_lists_2)))
    print()


def test_4():
    print("Задание 4*: Генератор для любой вложенности")
    
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator_deep(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):
        assert flat_iterator_item == check_item

    assert list(flat_generator_deep(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    assert isinstance(flat_generator_deep(list_of_lists_2), types.GeneratorType)
    
    print("✓ Тест 4 пройден успешно")
    print("Результат:", list(flat_generator_deep(list_of_lists_2)))
    print()


if __name__ == '__main__':
    print("=" * 60)
    print("Тестирование всех заданий по итераторам и генераторам")
    print("=" * 60)
    print()
    
    test_1()
    test_2()
    test_3()
    test_4()
    
    print("=" * 60)
    print("Все тесты пройдены успешно!")
    print("=" * 60)