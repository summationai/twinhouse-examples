"""Create a table, insert rows and read them back on a BigQuery twinhouse.

The table goes in the tpch dataset, which run.sh gets by creating the
twinhouse with --seed tpch.

Expects TWINHOUSE_TOKEN in the environment. run.sh creates the twinhouse and
sets it for you.
"""

import os

from google.api_core.client_options import ClientOptions
from google.cloud import bigquery
from google.oauth2.credentials import Credentials

client = bigquery.Client(
    project="twin",
    credentials=Credentials(token=os.environ["TWINHOUSE_TOKEN"]),
    client_options=ClientOptions(api_endpoint="https://twinhouse.agent.cloud"),
)
cfg = bigquery.QueryJobConfig(default_dataset="twin.tpch", use_query_cache=False)


def run(sql):
    return client.query(sql, job_config=cfg).result()


run("CREATE TABLE example_events (id INT64, name STRING)")
run("INSERT INTO example_events (id, name) VALUES (1, 'created'), (2, 'queried')")
for row in run("SELECT id, name FROM example_events ORDER BY id"):
    print(tuple(row.values()))
