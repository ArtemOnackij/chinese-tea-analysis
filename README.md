(SQL_1.csv)Первым делом была задача узнать самые популярные и непопулярные категории чая а так же минимальный,средний и максимальный уровень окисления. 
select category, count(*) as count, avg(oxidation_level) as average_oxedation,
   MIN(oxidation_level) as min_oxedation_level,
   max(oxidation_level) as max_oxedation_level from chinese_tea_dataset 
   group by category 
   order by count desc;

(SQL_2.csv) Так же нужно было присвоить каждому чаю в каждой категории порядковый номер на основе их уровней окисления, то есть узнать какой чай самый ферминтированный, какой после него и т.д.
select category, name_en, oxidation_level,  
 Dense_rank() over (Partition by category order by oxidation_level desc) as oxidation_rank 
 from chinese_tea_dataset ctd 
 order by category, oxidation_rank;

(SQL_3.csv)Расчет процентной доли каждой категории чая от общего объема базы данных с помощью оконных функций
select category, count(*) as tea_count,
round(count(*) * 100 / sum(count(*)) over(), 2) as category_share_percent 
 from chinese_tea_dataset
 group by category
 order by tea_count desc;

(SQL_4.csv)Фильтрация сгруппированных данных с помощью HAVING: выбор категорий со средним уровнем окисления выше 30%
 select category, avg(oxidation_level) as average_oxidation from chinese_tea_dataset
 group by category having average_oxidation >= 0.30
 order by average_oxidation desc;

(SQL_5.csv)Сегментация сортов чая по уровню окисления (Low, Medium, High) с использованием конструкций CASE 
 select category, case 
 when oxidation_level < 0.20 then 'low'
 when oxidation_level between 0.20 and 0.60 then 'medium'
 else 'high'
 end as oxidation_group,count(*) as tea_count from chinese_tea_dataset
 group by oxidation_group
 order by tea_count desc;

(SQL_6.csv)Использование вложенного подзапроса для фильтрации сортов чая с уровнем окисления выше среднего по всей базе данных. 
 select name_en, category, oxidation_level from chinese_tea_dataset 
where oxidation_level > (select avg(oxidation_level) as avg_oxidation from chinese_tea_dataset)
order by oxidation_level desc;

(SQL_7.csv)Использование CTE для предварительного расчета агрегатов по категориям и последующей фильтрации результатов.
 with category_stats as (
select category,count(*) as tea_count,
round(avg(oxidation_level), 2) as avg_oxidation 
from chinese_tea_dataset 
group by category)
select * from category_stats
where category_stats.tea_count > 10
order by avg_oxidation desc;



(Main.py) # Для автоматизации анализа и построения графиков использовался Python.

Используемые библиотеки: pandas, matplotlib
 Скрипт: [`main.py`](main.py)

Результат визуализации:
 ![Oxidation Chart](tea_oxidation.png)
