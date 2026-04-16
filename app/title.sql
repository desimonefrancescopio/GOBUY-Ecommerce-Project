DROP TABLE IF EXISTS posts;

CREATE TABLE posts( 
id INTEGER PRIMARY KEY AUTOINCREMENT,
titolo TEXT,
info TEXT);

insert into posts (titolo, info) values ('Sviluppatori', 'Matteo Annunziata, Andrea Romano, Francesco Pio De Simone');
