# База данных

### `CREATE`

Создает объект: Таблица, база, индекс
```sql
CREATE TABLE employees (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  salary NUMERIC
)
```

### `TABLE`

Указывает, что создается или изменяется таблица
```sql
CREATE TABLE departaments(
  id SERIAL PRIMARY KEY,
  name TEXT,
)
```

### `ALTER`

Изменяет существубщий объект

```sql
ALTER TABLE employees
ADD COLUMN email TEXT
```

### `ADD`
Добавляет колонку, ограничения
```sql
ALTER TABLE employees
ADD COLUMN phone TEXT
```

### `DROP`
Удаляет объект (таблицу)
```sql
DROP TABLE projects;
```

### `IF EXISTS`
Позволяет избежать ошибки, если объекта нет
```sql
DROP TABLE IF EXISTS old_projects;
```

### `IF NOT EXISTS`
Создает объект только если он не существует
```sql
CREATE TABLE IF NOT EXISTS departaments (
id SERIAL PRIMARY KEY,
name TEXT
);
```

### `RENAME`
Переминовывет объекты
```sql
ALTER TABLE employees
RENAME COLUMN name to full_name;
```

### `TRUNCATE`
Быстро очищает таблицу
```sql
TRUNCATE TABLE projects;
```

## 2. Работа с данными
### `SELECT`
Выбирает данные
```sql
SELECT name, salary FROM employees;
```

### `FROM`
Указывает источник данных
```sql
SELECT name, salary FROM employees; 
```
### `INSERT`
Добавляет строки 
```sql
INSERT INTO departments(name)
VALUES ('id'), ('HR'), ('Finance');
```

### `INTO`
Указывает, куда вставлять данные
```sql
INSERT INTO employees(name, salary, demaptment_id)
VALUES ('Анна', 12000, 1);

```

### `VALUES`
Передвет конкретные значения
```sql
INSERT INTO projects(name, employee_id, budget)
VALUES ('CRM sYSTEM', 1, 500000);
```

## 2. Работа с данными

### 'UPDATE'
Обновляет строки
```sql
UPDATE employees
SET salary = salary * 1.10
WHERE departament_id = 1;
```

### 'SET'
Задает новые значения при 'UPDATE'
```sql
UPDATE projects
SET is_active = FALSE
WHERE budget < 100000;
```

### 'DELETE'
Удаляет строки
```sql
DELETE FROM employees
WHERE salary < 50000;
```

## 3. Фильтрация данных

### 'WHERE'
Фильтрует строки
```sql
SELECT *
FROM employees
WHERE salary > 100000
```

### 'AND'
Оба условия должны быть истинными
```sql
SELECT *
FROM employees
WHERE salary > 100000
    AND departament_id = 1;
```

### 'OR'
Хотя бы одно условия должны быть истинными.
```sql
SELECT *
FROM employees
WHERE salary > 100000
     OR departament_id = 1;
```


### 'NOT'
Отрицание условия.
```sql
SELECT *
FROM employees
WHERE NOT is_active
```


### 'IN'
Проверяет, входит ли значение в список
```sql
SELECT *
FROM employees
WHERE departament_id IN (1, 2);
```

### 'NOT IN'
Проверяет, что значение нет в списке
```sql
SELECT *
FROM employees
WHERE departament_id NOT IN (1, 2);
```

### 'BETWEEN'
Проверяет диапазон
```sql
SELECT *
FROM employees
WHERE salary BETWEEN 80000 AND 150000
```

### 'LIKE'
Поиск по шаблону
```sql
SELECT *
FROM employees
WHERE name LIKE "A%";
```

### 'ILIKE'
Поиск по шаблону
```sql
SELECT *
FROM employees
WHERE name LIKE "a%";
```


### 'IS NULL'
Проверяет значение на 'NULL'
```sql
SELECT *
FROM employees
WHERE departament-id IS NULL;
```



### 'IS NOT NULL'
Проверяет, что значение не 'NULL'
```sql
SELECT *
FROM employees
WHERE departament-id IS NOT NULL;
```

### 'EXISTS'
Проверяет существование
```sql
SELECT *
FROM departments AS d
WHERE EXISTS (
    SELECT 1
    FROM employees AS e
    WHERE e.departments_id = d.id
)
```

## 4. Сортировка и ограничение результата

### 'ORDER BY'
Сортирует результат.
```sql
SELECT *
FROM employees
ORDER BY salary;
```

### 'ASC'
Сортировка по возрастанию
```sql
SELECT *
FROM employees
ORDER BY salary ASC;
```

### 'DESC'
Сортировка по убыванию
```sql
SELECT *
FROM employees
ORDER BY salary DESC;
```

### 'LIMIT'
Ограничивает количество строк.
```sql
SELECT *
FROM employees
ORDER BY salary DESC
LIMIT 5;
```

### 'OFFSET'
Пропускает указанное количество строк.
```sql
SELECT *
FROM employees
ORDER BY id
LIMIT 10 OFFSET 20
```

## 5. Группировка и агрегаты

### 'GROUP BY'
Группирует строки.
```sql
SELECT department_id, COUNT(*) as employee_count
FROM employees
GROUP BY department_id
```

### 'HAVING'
Фильтрует группы после 'GROUP BY'
```sql
SELECT department_id, AVG(salary) as avg_salary
FROM employees
GROUP BY department_id
HAVING AVG(salary) > 100000
```

### 'COUNT'
Считает  строки.
```sql
SELECT COUNT(*)
FROM employees
```

### 'SUM'
Суммирует значения.
```sql
SELECT SUM(budget)
FROM projects;
```

### 'AVG'
Считает среднее.
```sql
SELECT AVG(salary)
FROM employees;
```

### 'MIN'
Минимальное значение.
```sql
SELECT MIN(salary)
FROM employees;
```


### 'MAX'
Максимальное значение.
```sql
SELECT MAX(salary)
FROM employees;
```

### 'DISTINCT'
Убирает дубликаты
```sql
SELECT DISTINCT department_id
FROM employees;
```

## 6. Соединение таблиц

### 'JOIN'
Соединяет таблицы.
```sql
SELECT e.name, d.name as department
FROM employees AS e
JOIN departments d ON e.department_id = d.id;
```

### 'INNER JOIN'
Тоже, что и обычный 'JOIN': показывет только совпавшие строки.
```sql
SELECT e.name, p.name AS project
FROM employees AS e
INNER JOIN projects p ON p.employee_id = e.id;
```

### 'LEFT JOIN'
Показывает все строки из левой таблицы, даже если справа нет совпадений.
```sql
SELECT e.name, p.name AS project
FROM employees AS e
LEFT JOIN projects p ON p.employee_id = e.id;
```

### 'RIGHT JOIN'
Показывает все строки из правой таблицы.
```sql
SELECT e.name, p.name AS project
FROM employees AS e
RIGHT JOIN projects p ON p.employee_id = e.id;
```

### 'FULL JOIN'
Показывет все строки из обеих таблиц.
```sql
SELECT e.name, p.name AS project
FROM employees AS e
FULL JOIN projects p ON p.employee_id = e.id;
```

### 'ON'
Условие соединения
```sql
SELECT *
FROM employees AS e
JOIN departments d ON e.department_id = d.id
```

## 7. Алиасы

### 'AS'
Дает псевдоним колонке или таблице.
```sql
SELECT name AS employee_name,
      salary AS monthly_salary
FROM employees AS e
```

```sql
SELECT e.name
FROM employees e
```

## 8. Ограничение таблиц

### 'PRIMARY KEY'
Главный ключ.
```sql
CREATE TABLE departments(
     id SERIAL PRIMARY KEY,
     name TEXT
)
```

### 'FOREIGN KEY'
Внешний ключ.
```sql
CREATE TABLE employees(
     id SERIAL PRIMARY KEY,
     name TEXT,
     department_id INT,
     FOREIGN KEY (department_id) REFERENCES departments (id)
)
```

Короткая запись
```sql
department_id INT REFERENCES departments(id),
```

### 'REFERENCES'
Указывает, на какую таблицу и колонку ссылается ключ.
```sql
department_id INT REFERENCES departments(id),
```

### 'NOT NULL'
Запрещает NULL
```sql
name TEXT NOT NULL
```

### 'NULL'
Отсутствует значение.
```sql
INSERT INTO employees (name, salary, department_id)
VALUES ('Иван', NULL, 1)
```

### 'UNIQUE'
Значение должно быть уникальным.
```sql
ALTER TABLE employees
ADD CONSTRAINT unique_employee_email UNIQUE(email)
```

### 'CONSTRAINT'
Дает имя ограничению.
```sql
ALTER TABLE employees
ADD CONSTRAINT salary_positive CHECK (salary > 0);
```

### 'CHECK'
Проверяет условие.
```sql
ALTER TABLE employees
ADD CONSTRAINT salary_positive CHECK (salary > 0);
```

### 'DEFAULT'
Значение по умолчанию.
```sql
ALTER TABLE projects
ALTER COLUMN is_active SET DEFAULT TRUE;
```

## 9. Типы данных

### 'INT / INTEGER'
Хранит целые числа без дробной части
```sql
CREATE TABLE employees(
       id INT,
       name TEXT,
       age INT
)
```

### 'SMALLINT'
Хранит небольшие целые числа
```sql
CREATE TABLE products(
       id INT,
       name TEXT,
       rating SMALLINT
)
```

### 'BIGINT'
Хранит очень большие числа
```sql
CREATE TABLE videos(
       id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
       title TEXT NOT NULL,
       views BIGINT DEFAULT 0
)
```


### 'SERIAL'
Создает автоматически увеличивающийся числовой id
```sql
CREATE TABLE departments(
       id SERIAL PRIMARY KEY,
       name TEXT NOT NULL
  
)
```

### 'GENERATED'
Генерирует значение средствами базы данных
```sql
CREATE TABLE departments(
       id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
       name TEXT NOT NULL
  )
```

### 'ALWAYS'
Всегда генерирует значение автоматически
```sql
CREATE TABLE departments(
       id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
       name TEXT NOT NULL
  )
```

### 'TEXT'
Хранит текст без ограничения длины 
```sql
CREATE TABLE employees(
       id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
       name TEXT NOT NULL,
       bio TEXT
  )
```

### 'VARCHAR'
Хранит текст с ограниченной длинной
```sql
CREATE TABLE users(
       id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
       email VARCHAR(255),
       username VARCHAR(50)
  )
```

### 'CHAR'
Хранит строку фиксированной длины
```sql
CREATE TABLE countries(
       id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
       code CHAR(2),
       name TEXT NOT NULL
  )
```

### 'NUMERIC'
Хранит точные числовые значения
```sql
CREATE TABLE employees(
       id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
       name TEXT NOT NULL,
       salary NUMERIC(10, 2)
  )
```

### 'DECIMAL'
Хранит  точные дробные числа
```sql
CREATE TABLE products(
       id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
       name TEXT NOT NULL,
       price DECIMAL(10, 2)
  )
```

### 'BOOLEAN'
Хранит логическое значение true или false
```sql
CREATE TABLE users(
       id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
       name TEXT NOT NULL,
       is_active BOOLEAN DEFAULT TRUE
  )
```


### 'DATE'
Хранит дату без времени '2026-05-20'
```sql
CREATE TABLE employees(
       id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
       name TEXT NOT NULL,
       assigned_at DATE
  )
```

### 'TIME'
Хранит время без даты '18:35:00'
```sql
CREATE TABLE lessons(
      id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
      title TEXT NOT NULL,
      start_time TIME,
      end_time TIME
  )
```

### 'TIMESTAMP'
Хранит дату со временем '2026-05-20 18:35:00'
```sql
CREATE TABLE lessons(
      id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
      title TEXT NOT NULL,
      start_time TIME,
      end_time TIME
  )
```

### 'ENUM'
Ограничивает значение заданным набором
```sql
CREATE TYPE order_status AS ENUM ('new', 'paid', 'shipped', 'cancelled')
CREATE TABLE orders(
       id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
       status_order order_status DEFAULT 'new'
  )
```

### 'NULL'
Обозначает отсутствие значение
```sql
CREATE TABLE users(
       id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
       first_name TEXT NOT NULL,
       middle_name TEXT
  )
```

## 10. Условные выражения

### 'CASE'
Условная логика внутри SQL
```sql
SELECT name,
    salary,
    CASE
        WHEN salary >= 15000 THEN 'high'
        WHEN salary >= 80000 THEN 'medium'
        ELSE 'low'
    END AS salary_level
FROM employees;
```

### 'WHEN'
Создает условие внутри 'CASE'
```sql
     CASE
         WHEN salary >= 15000 THEN 'high'
         WHEN salary >= 80000 THEN 'medium'
         ELSE 'low'
     END AS salary_level
```


### 'THEN'
Указывет какой результат необходимо вернуть если WHEN будет истинным
```sql
     CASE
         WHEN salary >= 15000 THEN 'high'
         WHEN salary >= 80000 THEN 'medium'
         ELSE 'low'
     END AS salary_level
```

### 'ELSE'
Задает результат, если ни одно условие 'WHEN' не подошло
```sql
     CASE
         WHEN salary >= 15000 THEN 'high'
         WHEN salary >= 80000 THEN 'medium'
         ELSE 'low'
     END AS salary_level
```

### 'COALESCE'
Возвращает первое значение, которое не является 'NULL'
```sql
    SELECT
        name,
        COALESCE(salary, 0) as salary
    FROM employees;
```








































    






    
