"""Create a table, insert rows and read them back on a Snowflake twinhouse.

Expects TWINHOUSE_TOKEN in the environment. run.sh creates the twinhouse and
sets it for you.
"""

import os

import snowflake.connector

conn = snowflake.connector.connect(
    account="twin",
    user="example",  # any user name works; the token is the password
    password=os.environ["TWINHOUSE_TOKEN"],
    host="twinhouse.agent.cloud",
    port=443,
    protocol="https",
    database="TWIN",
    schema="PUBLIC",
)

try:
    cur = conn.cursor()
    cur.execute("CREATE TABLE example_events (id INTEGER, name VARCHAR)")
    cur.execute(
        "INSERT INTO example_events (id, name) VALUES (1, 'created'), (2, 'queried')"
    )
    cur.execute("SELECT id, name FROM example_events ORDER BY id")
    for row in cur.fetchall():
        print(row)
finally:
    conn.close()
