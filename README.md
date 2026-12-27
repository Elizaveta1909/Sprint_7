# Sprint_7

# API автотесты для сервиса Яндекс Самокат

Документация - https://qa-scooter.education-services.ru/docs/#api-Orders-GetOrdersPageByPage

Команда для запуска — pytest -v.

# Тесты на 3 функциональности в папке tests:

test_create_courier.py - проверка создания курьера
test_login_courier.py - проверка входа курьера
test_create_order.py - проверка создания заказа
test_order_list.py - проверка отображения списка заказов

# Файлы с методами в папке helpers:

helpers_courier.py - методы для test_create_courier.py
helpers_login.py - методы для test_login_courier.py
helpers_order.py - методы для test_create_order.py

# Файл с урлами: 

urls.py