import time
import sqlite3
import pandas as pd
from tabulate import tabulate

def query(q):
    cur = cursor.execute(q)
    desc = cur.description
    desc = [c[0] for c in (desc if desc is not None else [])]
    data = cursor.fetchall()
    return [data, desc]

def dropTables(blacklist=[]):
    query("PRAGMA foreign_keys = OFF;")
    tableNames = list(map(lambda t: t[0], query("SELECT name FROM sqlite_master;")[0]))
    for t in tableNames:
        if blacklist==None or t in blacklist:
            query(f'DROP TABLE IF EXISTS {t}')
    query("PRAGMA foreign_keys = ON;")



start_time = time.time()

csvs = ["./data/test2.csv", "./data/test.csv", "./data/Earthquake_Epicenter_(1971-2008).csv", "./data/Air_Quality.csv","./data/netflix_movies.csv"]
db_paths = ["./data/DBs/mydb_manual.db"] + [f'./data/DBs/mydb_auto_{index}_{k.split("/")[-1][:-4]}.db' for index, k in enumerate(csvs)]

dbIndex = 0
csvIndex = 4

conn = sqlite3.connect(db_paths[dbIndex])
cursor = conn.cursor()

print(f'Selected DB: {db_paths[dbIndex]} \nSelected CSV: {csvs[csvIndex]}\n\n')

ans = ""
while ans != "exit":
    ans = input("\n> ")

    if ans == "exit": 
        continue

    elif ans == "clear": 
        print("\033c", end="")
        continue

    elif ans == "changeDB":
        ans = input(f'Give index to: [{", ".join(db_paths)}]\n')
        try:
            dbIndex = int(ans)
        except:
            continue
        conn.close()
        conn = sqlite3.connect(db_paths[dbIndex])
        cursor = conn.cursor()
        continue

    elif dbIndex==0 and ans == "changeCSV":
        ans = input(f'Give index to: [{", ".join(csvs)}]\n')
        try:
            csvIndex = int(ans)
        except:
            continue
        dropTables(None)
        ogTableName = "data"
        df = pd.read_csv(csvs[csvIndex])
        df.to_sql(ogTableName, conn, if_exists="replace", index=False)
        continue
    
    elif len(ans) > 0:
        with open("output.sql", "w", encoding="utf-8") as f:
            try:
                q = query(ans)
                conn.commit()
                f.write(tabulate(q[0], headers=q[1], tablefmt="grid", maxcolwidths=120))
            except Exception as e:
                f.write(str(e))
        f.close()



conn.close()
elapsed = time.time() - start_time
print(f'Total execution time: {elapsed:.4f} s')