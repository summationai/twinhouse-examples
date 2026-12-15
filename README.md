# Twinhouse examples

[Twinhouse](https://twinhouse.agent.cloud) provides hosted, disposable Snowflake and BigQuery stand-ins ("twinhouses") for AI agents and tests.

Each twinhouse has its own token (`TWINHOUSE_TOKEN`), which the official
drivers use as the password or access token. A twinhouse lives up to 24
hours at a time: its expiry is never more than 24 hours away. Both engines are in beta, so check the
[known gaps](https://twinhouse.agent.cloud/?section=trust) before you rely on a
result.

## Examples

| Example | What it does | Prerequisites |
| --- | --- | --- |
| [snowflake-python](snowflake-python/) | Creates a Snowflake twinhouse, then CREATE TABLE, INSERT and SELECT with snowflake-connector-python, then destroys it | Plan, CLI, jq, Python 3 |
| [bigquery-python](bigquery-python/) | The same with google-cloud-bigquery | Plan, CLI, jq, Python 3 |
| [dbt-snowflake](dbt-snowflake/) | Creates a Snowflake twinhouse, runs `dbt debug`, `seed`, `run` and `test` (one seed, one model, one test), destroys it | Plan, CLI, jq, Python 3 |
| [dbt-bigquery](dbt-bigquery/) | The same with dbt-bigquery | Plan, CLI, jq, Python 3 |
| [mcp](mcp/) | Connects an agent to the Twinhouse MCP server | Plan, an MCP client |

Prerequisites:

- **Plan:** a Twinhouse account with an active plan. Creating a twinhouse
  without one fails with `billing.required` (CLI exit code 5). See
  [pricing](https://twinhouse.agent.cloud/pricing).
- **CLI:** install the `twinhouse` CLI and sign in:

  ```sh
  curl -fsSL https://twinhouse.agent.cloud/install | sh
  twinhouse login --host https://twinhouse.agent.cloud
  ```

- **jq** to read the JSON that `twinhouse create --json` prints.

## Local runs

```sh
cd snowflake-python
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
./run.sh
```

Each `run.sh` creates a twinhouse with `--ttl 1h` (`--seed tpch` for
bigquery-python, `--seed empty` for the others), runs the example, and
destroys the twinhouse in an exit trap. If the script stops before it can read
the twinhouse id, the twinhouse stops when its TTL ends.

To run `example.py` or the dbt commands against a twinhouse you already have, set
`TWINHOUSE_TOKEN` to its token and run them directly.

## Agent runs

An agent with a shell can run the same `run.sh` scripts on a machine where the
`twinhouse` CLI is signed in. An agent connected to the
[MCP server](mcp/) can create, query and destroy a twinhouse itself.

## More

- [CLI & MCP guide](https://twinhouse.agent.cloud/guide)
- [Pricing](https://twinhouse.agent.cloud/pricing)

## License

[MIT](LICENSE)
