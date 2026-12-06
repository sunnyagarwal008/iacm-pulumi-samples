# iacm-pulumi-samples

Small Pulumi projects used to test Pulumi support in Harness IaCM. Each creates a private S3
bucket, a public access block and a versioning child, and exports one plain and one secret output.

| Directory | Runtime |
|---|---|
| `typescript/` | Node.js (npm) |
| `python/` | Python (pip, virtualenv) |

Backend: `s3://sunny-pulumi-state-405768071837?region=ap-south-1`. Secrets provider: `passphrase`
(set `PULUMI_CONFIG_PASSPHRASE`). Stack: `dev`.
