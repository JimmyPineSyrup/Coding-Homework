create database if not exists db_registra;
use db_registra;
create table if not exists tbl_student(
st_ID int unsigned not null auto_increment primary key,
first_name varchar(100) not null,
last_name varchar(100) not null,
email varchar(100) not null CHECK (email REGEXP '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}$'),
birth_date date not null CHECK (birth_date < '2015-01-01')
);
show tables;
select * from tbl_student;