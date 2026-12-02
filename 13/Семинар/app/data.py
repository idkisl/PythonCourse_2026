import csv

# Готовая загрузка данных. Запускайте сервер из папки app.
tasks = []

with open('tasks.csv', encoding='utf-8') as file:
    for row in csv.DictReader(file):
        row['id'] = int(row['id'])
        row['assignee_id'] = int(row['assignee_id'])
        row['estimate_hours'] = int(row['estimate_hours'])
        tasks.append(row)
