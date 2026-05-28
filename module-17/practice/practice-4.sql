CREATE TABLE Curators (
    curator_id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    surname TEXT NOT NULL
);

CREATE TABLE GroupsCurators (
    id SERIAL PRIMARY KEY,
    curator_id INTEGER NOT NULL REFERENCES Curators(curator_id) ON DELETE CASCADE,
    group_id INTEGER NOT NULL REFERENCES Groups(group_id) ON DELETE CASCADE,
    UNIQUE (curator_id, group_id)
);

CREATE TABLE Subjects (
    subject_id SERIAL PRIMARY KEY,
    subject_name TEXT NOT NULL UNIQUE
);

CREATE TABLE Lectures (
    lecture_id SERIAL PRIMARY KEY,
    subject_id INTEGER NOT NULL REFERENCES Subjects(subject_id) ON DELETE CASCADE,
    teacher_id INTEGER REFERENCES Teachers(teacher_id) ON DELETE SET NULL,
    lecture_room TEXT NOT NULL
);

CREATE TABLE GroupsLectures (
    id SERIAL PRIMARY KEY,
    group_id INTEGER NOT NULL REFERENCES Groups(group_id) ON DELETE CASCADE,
    lecture_id INTEGER NOT NULL REFERENCES Lectures(lecture_id) ON DELETE CASCADE,
    UNIQUE (group_id, lecture_id)
);


INSERT INTO Curators (name, surname) VALUES
('Анна', 'Николаевна'),
('Дмитрий', 'Николаев');

INSERT INTO GroupsCurators (curator_id, group_id) VALUES
(1, 1), 
(2, 2);

INSERT INTO Subjects (subject_name) VALUES
('Программирование'),
('Анализ данных'),
('Финансы'),
('Database Theory');

INSERT INTO Lectures (subject_id, teacher_id, lecture_room) VALUES
(1, 1, 'A101'), 
(2, 2, 'B103'), 
(4, 1, 'P107'); 

INSERT INTO GroupsLectures (group_id, lecture_id) VALUES
(1, 1), 
(2, 2),
(1, 3), 
(2, 3); 




select t.first_name, t.last_name, g.group_name
from Teachers t cross join groups g;


ALTER TABLE Faculties ADD COLUMN IF NOT EXISTS financing DECIMAL(15,2) DEFAULT 0 CHECK (financing >= 0);
ALTER TABLE Departments ADD COLUMN IF NOT EXISTS financing DECIMAL(15,2) DEFAULT 0 CHECK (financing >= 0);

select distinct f.faculty_name
from Faculties f
join Departments d on f.faculty_id = d.faculty_id 
where d.financing > f.financing;

-- 3
select c.surname, g.group_name
from Curators c
join GroupsCurators gc on c.curator_id = gc.curator_id
join groups g on gc.group_id = g.group_id;


select distinct t.first_name, t.last_name
from Teachers t
join Lectures l on t.teacher_id = l.teacher_id
join GroupsLectures gl on l.lecture_id = gl.lecture_id
join groups g on gl.group_id = g.group_id  
where l.lecture_room = 'P107';


select distinct t.last_name, f.faculty_name
from Teachers t
join Departments d on t.department_id = d.department_id
join Faculties f on d.faculty_id = f.faculty_id;


select d.department_name, g.group_name
from Departments d
join Groups g ON d.faculty_id = g.faculty_id
order by d.department_name, g.group_name;


select distinct s.subject_name
from Subjects s
join Lectures l on s.subject_id = l.subject_id
join Teachers t on l.teacher_id = t.teacher_id 
where t.first_name = 'Samantha' and t.last_name = 'Adams';


select distinct d.department_name
from Departments d 
join Teachers t on d.department_id = t.department_id 
join Lectures l on t.teacher_id = l.teacher_id 
join Subjects s on l.subject_id = s.subject_id 
where s.subject_name = 'Database Theory';


select g.group_name
from groups g
join Faculties f on g.faculty_id = f.faculty_id 
where f.faculty_name = 'Факультет информационных технологий (бакалавриат)';


select g.group_name, f.faculty_name
from groups g
join Faculties f on g.faculty_id = f.faculty_id 
where g.year_of_study = 3;


select 
	t.first_name || ' ' || t.last_name as full_name,
	s.subject_name,
	g.group_name
from Teachers t 
join Lectures l on t.teacher_id = l.teacher_id 
join Subjects s on l.subject_id = s.subject_id 
join GroupsLectures gl on l.lecture_id = gl.lecture_id 
join groups g on gl.group_id = g.group_id 
where l.lecture_room = 'B103';