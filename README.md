# v2commerce-cart-app-service

test-insights-api-finalv1

| | |
|---|---|
| **Flavor** | FastAPI (Python 3.12) |
| **Tier** | api |
| **Domain** | cart |
| **Product** | commerce-cart |
| **Owner** | group:default/nextgen-search-team |
| **CI/CD** | aws-codepipeline |

Scaffolded from the Amway service template via Projen.

## Local development

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 3000   # local dev server
pytest                                      # pytest
ruff check .                                # ruff check .
```

## Seed infrastructure (provisioned at scaffold-time)

_Seed-infra (CDK app-infra) lives in the Node/TypeScript service repo only. This flavor delegates infrastructure to the platform repo._

## Adding MORE infrastructure later

This service follows Amway's pattern: **infra is defined in code, not via the Backstage UI**. To add a new service-scoped resource:

1. Edit `cdk/app-infra/service-stack.ts` (Node service) or open a PR to the platform `app-infra` repo (Python / Java services).
2. Re-run `npx projen` if you re-render this template — the `<PROJEN:USER-CONSTRUCTS-START>` block is preserved across regenerations.

## Pipelines

- **Lint stage**: true
- **Test stage**: true
- **Security scan stage**: true
- **Container build stage**: true
- **Deploy stage**: true

## Deployment topology — what is deployed, where

Below is the exact env × region matrix this service will land in. Every cell corresponds to one ArgoCD `Application` (one Kubernetes deployment instance) and one CodePipeline stage. The same container image SHA flows through every cell — no rebuilds per region/env.

| Env | us-east-1 |
|---|---|
| **dev** | [`v2commerce-cart-app-service-dev-us-east-1`](https://argocd.dep.altimetrik.io/applications/v2commerce-cart-app-service-dev-us-east-1) |
| **qa** | [`v2commerce-cart-app-service-qa-us-east-1`](https://argocd.dep.altimetrik.io/applications/v2commerce-cart-app-service-qa-us-east-1) |
| **uat** 🛡️ | [`v2commerce-cart-app-service-uat-us-east-1`](https://argocd.dep.altimetrik.io/applications/v2commerce-cart-app-service-uat-us-east-1) |
| **prod** | — |

🛡️ = manual approval gate before this env deploys.

### Quick links (also surfaced as clickable links on the Backstage entity page)

| Resource | Where |
|---|---|
| Source repo | [`priyankaajbhagatt-collab/v2commerce-cart-app-service`](https://github.com/priyankaajbhagatt-collab/v2commerce-cart-app-service) |
| Pull requests | [Open PRs](https://github.com/priyankaajbhagatt-collab/v2commerce-cart-app-service/pulls) |
| Slack — general | `#commerce-cart-general` |
| Slack — approvals | `#commerce-cart-approval` |
| CodePipeline (us-east-1) | [`v2commerce-cart-app-service-us-east-1-main`](https://us-east-1.console.aws.amazon.com/codesuite/codepipeline/pipelines/v2commerce-cart-app-service-us-east-1-main/view?region=us-east-1) |
| ECR repo (us-east-1) | [`v2commerce-cart-app-service`](https://us-east-1.console.aws.amazon.com/ecr/repositories/private/v2commerce-cart-app-service?region=us-east-1) |
| CloudWatch logs (us-east-1) | [`/aws/ecs/v2commerce-cart-app-service`](https://us-east-1.console.aws.amazon.com/cloudwatch/home?region=us-east-1#logsV2:log-groups/log-group/%2Faws%2Fecs%2Fv2commerce-cart-app-service) |

Environments enabled (with approval gates):
- **dev** — approval required: false
- **qa** — approval required: false
- **uat** — approval required: true

## Auto-approve + auto-merge

PRs on this repo are **auto-approved and auto-merged** when CI is green — no manual approval click required.

