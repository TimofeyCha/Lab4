from itertools import combinations


ROWS = 2
COLUMNS = 4
MAX_CELLS = ROWS*COLUMNS
TEST_CELLS = 7

items = dict()
with open('items.txt', encoding='utf-8') as file_items:
    for file_item in file_items.readlines():
        file_item = file_item.rstrip('\n').rstrip('*').split('\t')
        items[file_item[1]] = {
            "price": int(file_item[-1]),
            "cells": int(file_item[2][0])
        }

BASE_POINTS = sum(-value['price'] for value in items.values())+15


def gen_table_memo(items, max_cells=MAX_CELLS):

    table_prices = [[0 for _ in range(max_cells)] for __ in range(len(items))]

    for row, item in enumerate(items.values()):
        price = item['price']
        cells = item['cells']
        for col, current_limit in enumerate(range(1, max_cells + 1)):
            if row == 0:
                table_prices[row][col] = 0 if cells > current_limit else price
                continue
            prev_price = table_prices[row-1][col]
            if cells > current_limit:
                table_prices[row][col] = prev_price
            elif cells == current_limit:
                table_prices[row][col] = max(prev_price, price)
            else:
                price_rest = table_prices[row-1][col-cells]
                table_prices[row][col] = max(price_rest+price, prev_price)

    total_points = table_prices[-1][-1]*2 + BASE_POINTS
    return total_points, table_prices


def get_selected_items(table_prices, items):

    selected_items = []
    row = len(items) - 1
    col = len(table_prices[0]) - 1
    items_list = list(items.items())

    while row >= 0 and col >= 0:
        current_price = table_prices[row][col]
        if row == 0:
            if current_price > 0:
                selected_items.append(items_list[row][0])
            break
        prev_price = table_prices[row - 1][col]
        if current_price != prev_price:
            item_name, item_data = items_list[row]

            selected_items.append(item_name)
            col -= item_data['cells']
        row -= 1

    return selected_items


def print_result(total_point, selected_items, items):

    inventory = [['-' for _ in range(COLUMNS)] for _ in range(ROWS)]
    cell = 0

    for item in selected_items:
        item_cells = items[item]['cells']
        for _ in range(item_cells):
            row = cell // COLUMNS
            col = cell % COLUMNS
            inventory[row][col] = item
            cell += 1

    print('\n')

    for row in inventory:
        print(''.join(f'[{item}]' for item in row))

    print(f'Итоговые очки выживания: {total_points}')


def find_combinations(items, max_cells):
    items_list = list(items.items())
    results = []

    for count in range(len(items_list) + 1):
        for combination in combinations(items_list, count):
            cells = sum(item[1]['cells'] for item in combination)
            if cells > max_cells:
                continue

            price = sum(item[1]['price'] for item in combination)
            total_points = BASE_POINTS + 2 * price
            
            if total_points > 0:
                results.append({
                    'items': [item[0] for item in combination],
                    'cells': cells,
                    'points': total_points
                })

    return results


if __name__ == '__main__':
    total_points, table_prices = gen_table_memo(items)
    selected_items = get_selected_items(table_prices, items)

    print_result(total_points, selected_items, items)

    results_tests = find_combinations(items, TEST_CELLS)

    if results_tests:
        print(f"\nРешения найдены для {TEST_CELLS} ячеек")
        for result in results_tests:
            print(result)
    else:
        print(f"\nРешений нет для {TEST_CELLS} ячеек")

    results_combinations = find_combinations(items, MAX_CELLS)
    # results_combinations.sort(key=lambda result: result['points'],
    #                           reverse=True)
    print(f"\nВсего найдено комбинаций для {MAX_CELLS} ячеек:",
           results_combinations)
