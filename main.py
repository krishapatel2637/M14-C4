import sqlite3
import pandas as p
database = "basketball.sqlite"
c = sqlite3.connect(database)
tables = p.read_sql(""" SELECT name FROM sqlite_master WHERE type='table'; """, c)
print(tables)
null_rows = p.read_sql(""" SELECT * FROM Draft WHERE nameOrganizationFrom IS NULL; """, c)
print(null_rows)
earliest_teams = p.read_sql(""" SELECT * FROM Team ORDER BY year_founded ASC LIMIT 5; """,c)
print(earliest_teams)
latest_teams = p.read_sql("""SELECT * FROM Team ORDER BY year_founded DESC LIMIT 5; """, c)
print(latest_teams)