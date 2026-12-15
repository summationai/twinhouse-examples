# Twinhouse MCP server

Twinhouse has a remote MCP server, so an agent can create, query and destroy
its own twinhouses.

- URL: `https://twinhouse.agent.cloud/mcp`
- Transport: Streamable HTTP
- Sign-in: OAuth 2.0. The MCP tools only reach twinhouses in your signed-in
  account.
- Creating a twinhouse needs an active plan
  ([pricing](https://twinhouse.agent.cloud/pricing)).

You can see and manage connected agents at
[twinhouse.agent.cloud/agents](https://twinhouse.agent.cloud/agents).

## Claude Code

This is Claude Code's own command for adding a remote MCP server:

```sh
claude mcp add --transport http twinhouse https://twinhouse.agent.cloud/mcp
```

Then run `/mcp` in Claude Code and sign in with OAuth.

## Cursor and Claude Desktop

The Twinhouse guide doesn't give setup steps for these clients yet. Add the
URL above as a remote (Streamable HTTP) MCP server and sign in with OAuth when
the client asks, following your client's own instructions for remote servers.

## Tools

The guide names `twinhouse_create` and `twinhouse_query`. For example, this
call creates a Snowflake twinhouse seeded with TPC-H that lives for one hour:

```json
{
  "tool": "twinhouse_create",
  "arguments": {
    "name": "shop-demo",
    "engine": "snowflake",
    "seed": "tpch",
    "ttl_seconds": 3600
  }
}
```

The result includes the twinhouse id and a one-time `TWINHOUSE_TOKEN`. Keep
the token in environment variables only.

Without an active plan, `twinhouse_create` returns an error whose text starts
with `billing.required`.

## Example prompt

> Create a Snowflake twinhouse named orders-check, seeded with TPC-H, with a
> one-hour TTL. Run `SELECT COUNT(*) FROM orders` on it and tell me the result.
> Then destroy the twinhouse.
