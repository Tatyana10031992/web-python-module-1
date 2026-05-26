-- Создаём базу данных
CREATE DATABASE Birds;

-- Переименовываем базу данных
ALTER DATABASE Birds RENAME TO Cats;

-- Удаляем базу данных Cats (если это действительно нужно)
DROP DATABASE Cats;

-- Поскольку база данных удалена, для дальнейших операций её нужно создать заново.
-- Предположим, что для таблицы fruits_vegetables нужна новая БД (например, FoodDB).
CREATE DATABASE FoodDB;

-- Теперь переходим к работе с таблицей (переключитесь на нужную БД в вашем клиенте)
-- Например, в psql: \c FoodDB

-- Создаём таблицу fruits_vegetables
CREATE TABLE fruits_vegetables (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    type TEXT NOT NULL CHECK(type IN ('овощ', 'фрукт')),
    color TEXT,
    calories INTEGER,
    description TEXT
);

-- Добавляем тестовые данные
INSERT INTO fruits_vegetables (name, type, color, calories, description)
VALUES
('Яблоко', 'фрукт', 'красный', 52, 'Сладкий и сочный фрукт.'),
('Апельсин', 'фрукт', 'оранжевый', 47, 'Сочный цитрусовый фрукт, источник витамина C.'),
('Огурец', 'овощ', 'зелёный', 16, 'Хрустящий овощ.'),
('Капуста', 'овощ', 'зелёный', 25, 'Листовой овощ, используется в свежем и квашеном виде.');

-- Выполняем различные запросы к таблице
SELECT * FROM fruits_vegetables;
SELECT * FROM fruits_vegetables WHERE type = 'овощ';
SELECT * FROM fruits_vegetables WHERE type = 'фрукт';
SELECT name FROM fruits_vegetables;
SELECT DISTINCT color FROM fruits_vegetables;
SELECT * FROM fruits_vegetables
WHERE type = 'фрукт' AND color = 'красный';

SELECT * FROM fruits_vegetables
WHERE type = 'овощ' AND color = 'оранжевый';
