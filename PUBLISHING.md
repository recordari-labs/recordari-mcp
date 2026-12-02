# Publishing to the official MCP Registry

This repository holds **metadata only**. Publish [`audeo/server.json`](audeo/server.json) and [`mitto/server.json`](mitto/server.json) as two separate remote servers. Do not upload server source — there is none here.

Current schema: [`https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json`](https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json) (as of 2 December 2026). Official guides: [Publishing remote servers](https://modelcontextprotocol.io/registry/remote-servers), [Quickstart](https://modelcontextprotocol.io/registry/quickstart), [Authentication](https://modelcontextprotocol.io/registry/authentication).

The registry is in preview; breaking changes or data resets may occur.

## Chosen names (default in `server.json`)

| Product | `server.json` `name` | How you prove the namespace |
| --- | --- | --- |
| Audeo | `io.github.recordari-labs/audeo` | GitHub authentication as the `recordari-labs` organization |
| Mitto | `io.github.recordari-labs/mitto` | Same |

These names only need GitHub login (see the organization caveat below). They are the defaults checked into this repo.

## Alternative names (`ai.recordari/*`)

`recordari.ai` in reverse-DNS form is `ai.recordari`. After you verify that domain, you can also publish:

| Product | Alternative `name` |
| --- | --- |
| Audeo | `ai.recordari/audeo` |
| Mitto | `ai.recordari/mitto` |

The registry verifies namespace ownership, not ownership of the remote URL. If the remote URL is on a domain you control (`api.recordari.ai`), a domain namespace makes the server name and the endpoint look like the same publisher. You can publish both names later if you want; they would be separate registry records pointing at the same remotes.

To switch a file to the domain namespace, change only the `name` field, for example:

```json
"name": "ai.recordari/audeo"
```

Then authenticate with DNS or HTTP on `recordari.ai` and publish. Keep `version` in sync (or bump it) as required by the registry.

### DNS verification (domain namespace)

1. Generate an Ed25519 key and a TXT record (OpenSSL 3+; see the [official DNS instructions](https://modelcontextprotocol.io/registry/authentication)):

   ```bash
   MY_DOMAIN="recordari.ai"
   openssl genpkey -algorithm Ed25519 -out key.pem
   PUBLIC_KEY="$(openssl pkey -in key.pem -pubout -outform DER | tail -c 32 | base64)"
   echo "${MY_DOMAIN}. IN TXT \"v=MCPv1; k=ed25519; p=${PUBLIC_KEY}\""
   ```

2. Publish that TXT record on the **apex** of `recordari.ai` (not `_mcp-auth.recordari.ai` or `_mcp-registry.recordari.ai`).
3. After DNS has propagated:

   ```bash
   mcp-publisher login dns --domain "recordari.ai" --private-key key.pem
   ```

   Keep `key.pem` private. It is gitignored in this repo.

### HTTP verification (domain namespace)

Host a `mcp-registry-auth` file at `https://recordari.ai/.well-known/mcp-registry-auth`, then:

```bash
mcp-publisher login http --domain "recordari.ai" --private-key key.pem
```

The registry must be able to fetch that URL from its own infrastructure.

## Install `mcp-publisher`

Follow the [official install steps](https://modelcontextprotocol.io/registry/quickstart). Then, from each product directory:

```bash
cd audeo
mcp-publisher validate   # checks server.json without publishing
```

## GitHub authentication (default namespace)

```bash
mcp-publisher login github
```

**Organization caveat (important):** the interactive `mcp-publisher login github` device flow currently cannot publish to an organization namespace (`io.github.recordari-labs/*`). It only grants your personal `io.github.<username>/*` namespace. Tracking issue: [modelcontextprotocol/registry#1468](https://github.com/modelcontextprotocol/registry/issues/1468).

To publish as `recordari-labs` today you must prove an **Owner** role on the org, using one of:

- **GitHub Actions with OIDC** (recommended for a repeatable publish), or
- **A Personal Access Token**: `mcp-publisher login github --token <token>`
  - Classic PAT: `read:org` scope
  - Fine-grained PAT: Organization permissions → Members → Read-only, created for `recordari-labs`
  - No repository scopes are required

Ordinary org membership is not enough.

## Publish

After you are logged in with a method that matches the `name` in `server.json`:

```bash
cd audeo
mcp-publisher publish

cd ../mitto
mcp-publisher publish
```

`version` is `1.0.0` in both files (metadata version, not a product release). The official registry rejects the version string `latest` and version ranges. Bump the version when you intentionally replace a published record.

The `icons[].src` values point at `raw.githubusercontent.com/recordari-labs/recordari-mcp/...`. They resolve only after this repository exists and is public.

## What this repo will not contain

- MCP server source code, private API implementations, or secrets
- `RECORDARI_API_KEY` (optional for the tools-sync workflow; store it as a GitHub Actions secret if you use it)
- Domain verification private keys (`*.pem`, `mcp-registry-auth`)
