DROP TABLE IF EXISTS stati;

CREATE TABLE stati(
id INTEGER PRIMARY KEY AUTOINCREMENT,
stato TEXT);

insert into stati (stato) values ('Consegnato');
insert into stati (stato) values ('In Preparazione');
insert into stati (stato) values ('In consegna');

