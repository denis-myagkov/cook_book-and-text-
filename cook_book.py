# cook_book = {                                     # 1 задание
#   'Омлет': [
#     {'ingredient_name': 'Яйцо', 'quantity': 2, 'measure': 'шт.'},
#     {'ingredient_name': 'Молоко', 'quantity': 100, 'measure': 'мл'},
#     {'ingredient_name': 'Помидор', 'quantity': 2, 'measure': 'шт'}
#     ],
#   'Утка по-пекински': [
#     {'ingredient_name': 'Утка', 'quantity': 1, 'measure': 'шт'},
#     {'ingredient_name': 'Вода', 'quantity': 2, 'measure': 'л'},
#     {'ingredient_name': 'Мед', 'quantity': 3, 'measure': 'ст.л'},
#     {'ingredient_name': 'Соевый соус', 'quantity': 60, 'measure': 'мл'}
#     ],
#   'Запеченный картофель': [
#     {'ingredient_name': 'Картофель', 'quantity': 1, 'measure': 'кг'},
#     {'ingredient_name': 'Чеснок', 'quantity': 3, 'measure': 'зубч'},
#     {'ingredient_name': 'Сыр гауда', 'quantity': 100, 'measure': 'г'},
#     ]
#   }

from pprint import pprint

with open('recipes.txt', 'rt', encoding='utf-8') as file:
    cook_book = {}
    for line in file:
        dish_name = line.strip()
        ingrid_count = int(file.readline().strip())
        ingrids = []
        for _ in range(ingrid_count):
            ingrid_name, qty, measure = file.readline().strip().split(' | ')
            ingrids.append({
                'ingrid_name': ingrid_name,
                'qty': qty,
                'measure': measure
            })
        file.readline()
        cook_book[dish_name] = ingrids

# pprint(cook_book, indent=2, sort_dicts=False, width=144, compact=False)

def get_shop_list_by_dishes(dishes, pers_num):
    res = {}
    for dish in dishes:
        if dish in cook_book:
            for ingrid in cook_book[dish]:
                if ingrid['ingrid_name'] in res:
                    res[ingrid['ingrid_name']]['qty'] += int(ingrid['qty']) * pers_num
                else:
                    res[ingrid['ingrid_name']] = {'measure': ingrid['measure'],'qty': (int(ingrid['qty']) * pers_num)}
        else:
            print('\nНекоторых блюд нет в книге рецептов')
    print(f"\nКоличество гостей:{pers_num} \nНеобходимо закупить:")
    pprint(res, indent=1, sort_dicts=False, width=88)


get_shop_list_by_dishes(['Омлет', 'Запеченный картофель'], 5)





