show databases;
create database bookstore;
use bookstore;
create table books(book_id int primary key, title varchar(150), author varchar(100),category varchar(50), price decimal(10,2),stock int)

select * from books;
use bookstore;
select * from books;



