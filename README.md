# SocialGrid API — Python & Node.js SDK, CLI, n8n Templates & Agent Skill

Zero-dependency **Python** and **Node.js** clients, CLI, n8n workflow templates, and Claude Code / Codex `SKILL.md` for **[SocialGrid API](https://socialgridapi.social)** — a synchronous high-throughput REST API for public **Instagram**, **Meta Ad Library (EU DSA)**, **LinkedIn**, and **Facebook** data.

- **Website & Instant 30s Free Test Key**: https://socialgridapi.social
- **Hosted Remote HTTP MCP Server**: [`https://api.socialgridapi.social/mcp`](https://socialgridapi.social/claude-duet-cowork-social-connector/) (17 tools, free `tools/list` discovery)
- **Direct Telegram Sales & Engineering**: [`@socialgridapi`](https://t.me/socialgridapi)
- **Direct Email**: [`api@socialgridapi.social`](mailto:api@socialgridapi.social)
- **Full REST Docs (34 Endpoints)**: https://socialgridapi.social/docs/
- **OpenAPI 3.0.3 Spec**: https://socialgridapi.social/openapi.json
- **MCP Server (Claude / Cursor / Codex)**: https://github.com/yuwan-cumian/socialgrid-mcp-server
- **Pricing**: Non-expiring credits from **$0.35 / 1,000 requests** (1M wholesale = $350, with custom multi-million volume discounts), up to **200 RPS**, **$0 billed on transient 429/502/503 errors**, and **3,000 free evaluation calls**.

---

## Why Developers Use SocialGrid API

| Capability | Details | Docs |
| :--- | :--- | :--- |
| **Instagram Email Finder & Creator Contacts** | Public business emails, bio emails, WhatsApp/phone & Linktree/Beacons contact URLs | [IG Email Finder API](https://socialgridapi.social/instagram-api/email-finder/) |
| **Instagram Reels `save_count` & `share_count`** | Fetch bookmarks, shares, reposts, and IG vs FB cross-post splits | [Reels Saves API](https://socialgridapi.social/instagram-api/reels-save-count/) |
| **Instagram Account Based-In Country** | Verified region, join date & username history up to 200 RPS | [Account Country API](https://socialgridapi.social/instagram-api/account-country/) |
| **Carousel Slide-Level Usertags** | Exact `usertags` & `[x, y]` coordinates on every slide in `carousel_media[]` | [Carousel Tags API](https://socialgridapi.social/instagram-api/carousel-tags/) |
| **Meta Ad Library + EU DSA Reach** | Active creatives, days running, EU impression reach, payer/beneficiary & pixels | [Meta EU DSA API](https://socialgridapi.social/meta-ad-library-api/eu-transparency/) |
| **LinkedIn (Cookie-Free Proxycurl Alt)** | Company headcount, profiles, live jobs, JDs, people search & LinkedIn Ad Library | [LinkedIn API](https://socialgridapi.social/linkedin-api/) |
| **Facebook Public Data** | Page emails, video metrics, `first15sHook` transcripts, reviews, events & Marketplace | [Facebook API](https://socialgridapi.social/facebook-api/) |

---

## Python Quickstart (Zero Dependencies)

```bash
pip install "git+https://github.com/yuwan-cumian/socialgrid-instagram-api.git"
export SOCIALGRID_API_KEY="YOUR_API_KEY"
```

```python
from socialgrid import SocialGridClient

client = SocialGridClient()

# 1. Instagram Reels with save_count & share_count
reels = client.ig_reels("nike", include_saves=True, include_shares=True)
print(reels["data"]["items"][0])

# 2. Instagram Account Based-In Country (up to 200 RPS)
country = client.ig_account_country("nike", country_only=True)
print(country["data"])

# 3. Meta Ad Library EU DSA Reach
ads = client.meta_ads_search("Halara", country="DE", limit=10)
print(ads["data"]["count"])

# 4. LinkedIn Company Enrichment (Proxycurl replacement)
co = client.linkedin_company("openai")
print(co["data"]["name"], co["data"]["employeeCount"])
```

### CLI

```bash
socialgrid healthz
socialgrid ig-profile nike
socialgrid ig-reels nike
socialgrid ig-country nike
socialgrid meta-ads Halara --country US
socialgrid li-company openai
```

---

## Node.js 18+ Quickstart (Zero Dependencies)

```js
import { SocialGridClient } from "./js/index.mjs";

const client = new SocialGridClient(process.env.SOCIALGRID_API_KEY);
const reels = await client.igReels("nike", { includeSaves: true, includeShares: true });
console.log(reels.data.items[0]);
```

---

## Claude Code / Codex Agent Skill (`SKILL.md`)

```bash
mkdir -p ~/.claude/skills/socialgrid-api
curl -fsSL https://socialgridapi.social/skill.md -o ~/.claude/skills/socialgrid-api/SKILL.md
```

---

## n8n Workflow Template

Import [`n8n/instagram-reels-and-country-workflow.json`](n8n/instagram-reels-and-country-workflow.json) directly into n8n to enrich creator handles with Reels `save_count`, `share_count`, and Account Based-In country in parallel.

---

## 2027 Provider Pricing Benchmark

Full normalized 9-provider comparison: https://socialgridapi.social/guides/instagram-api-pricing-benchmark-2027/

## Contact, Benchmark Keys & Custom Volume Discounts

- **Telegram (Fastest)**: [`https://t.me/socialgridapi`](https://t.me/socialgridapi) (`@socialgridapi`)
- **Direct Email**: [`api@socialgridapi.social`](mailto:api@socialgridapi.social) (3,000-call benchmark keys, prepaid top-ups from $10, 5M–50M+/mo volume discounts, dedicated 200 RPS tiers & agency sub-keys)
- **Self-Serve 30s Free Key**: https://socialgridapi.social

## License

MIT
