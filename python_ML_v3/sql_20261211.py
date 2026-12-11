# %% 準備：4つのテーブルを作る
import sqlite3
import pandas as pd

con = sqlite3.connect(":memory:")  # メモリ上の SQLite（ファイルは作らない）
con.executescript("""
create table users(user_id int, user_name text);
insert into users values (1,'佐藤'),(2,'鈴木'),(3,'高橋'),(4,'田中');

create table classes(class_id int, class_name text);
insert into classes values (10,'A組'),(20,'B組');

create table exams(exam_id int, exam_name text, class_id int);
insert into exams values (101,'中間テスト',10),(102,'期末テスト',10),(201,'中間テスト',20);

create table scores(user_id int, exam_id int, score int);
insert into scores values (1,101,80),(2,101,65),(1,102,90),(2,102,71),(3,201,55),(4,201,88);
""")

def q(sql):
    """SQL を実行して、結果を DataFrame で表示する"""
    return pd.read_sql(sql, con)

print("SQLite", sqlite3.sqlite_version)
# %% 確認：exams の中身
q("select * from exams")

# %% 問い：試験ごとの平均点と最高点
q("""
SELECT
    e.exam_id,
    e.exam_name,
    ROUND(AVG(s.score), 1) AS avg_score,
    MAX(s.score) AS max_score
    FROM exams AS e
LEFT JOIN scores AS s
ON e.exam_id = s.exam_id
GROUP BY
    e.exam_id,
    e.exam_name
ORDER BY e.exam_id ASC
""")

# %%
q("""
WITH exam_class AS(
    SELECT
        e.exam_id,
        e.exam_name,
        c.class_name
    FROM exams AS e
    LEFT JOIN classes AS c
    ON e.class_id = c.class_id
),
ecs AS(
    SELECT
        ec.exam_id,
        ec.exam_name,
        ec.class_name,
        s.user_id,
        s.score,
        RANK() OVER (PARTITION BY ec.exam_id
            ORDER BY s.score DESC) AS rnk
    FROM exam_class AS ec
    JOIN scores AS s
    ON ec.exam_id = s.exam_id
)
SELECT
    ecs.exam_id,
    ecs.exam_name,
    ecs.class_name,
    u.user_name,
    ecs.score
FROM ecs
LEFT JOIN users AS u
ON ecs.user_id = u.user_id
WHERE rnk = 1
ORDER BY ecs.exam_id ASC
""")
# %%
