Диплом чать 3

тестируем https://stellarburgers.nomoreparties.site/

Используем  паттерн Page Object Model.
 
Тестируем в Google Chrome и Mozilla Firefox

очтеты в Allure

Тестируем:
- Восстановление пароля
- Личный кабинет
- Проверка основного функционала
- Раздел «Лента заказов»

Запуск тестов с сохранением результатов
`pytest tests/ --alluredir=allure-results`

Генерация HTML-отчёта
`allure generate allure-results -o allure-report --clean`

Открытие отчёта в браузере
`allure serve .\allure_results\`