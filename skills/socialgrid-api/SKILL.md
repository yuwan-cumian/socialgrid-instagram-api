---
name: socialgrid-api
description: >
  Query high-throughput public Instagram (profiles, posts, Reels save_count & share_count,
  carousel usertags, Stories, Highlights, Account Based-In country), Meta Ad Library
  (including EU DSA reach & payer data), LinkedIn (companies, profiles, jobs, ads), and
  Facebook (pages, videos, transcripts, reviews, events, Marketplace) via SocialGrid REST API.
---

# SocialGrid API Skill (Claude Code / Codex / Cursor)

- **Base URL**: `https://api.socialgridapi.social`
- **Auth Header**: `Authorization: Bearer $SOCIALGRID_API_KEY` (or `X-API-Key: $SOCIALGRID_API_KEY`)
- **Pricing**: From `$0.35 / 1k` calls (1M wholesale) + custom multi-million volume discounts; non-expiring credits; `$0` on transient `429/502/503` errors.
- **MCP Server**: `https://github.com/yuwan-cumian/socialgrid-mcp-server`
- **Python & Node SDK**: `https://github.com/yuwan-cumian/socialgrid-instagram-api`
- **Free Quota Check**: `GET https://api.socialgridapi.social/v1/usage`
- **Free Route Discovery**: `GET https://api.socialgridapi.social/v1/catalog`
- **Instant Free Key**: `https://socialgridapi.social/` (30-second email verification)
- **Prepaid Top-Up ($10+)**: `https://socialgridapi.social/prepaid/`

## Install

```bash
mkdir -p ~/.claude/skills/socialgrid-api && curl -fsSL https://socialgridapi.social/skill.md -o ~/.claude/skills/socialgrid-api/SKILL.md
```

## Quickstart Examples

```bash
# 1. Instagram Reels with save_count & share_count
curl -sS -X POST "https://api.socialgridapi.social/v1/instagram/reels" \
  -H "Authorization: Bearer $SOCIALGRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username":"nike","includeSaves":true,"includeShares":true}'

# 2. Instagram Account Based-In Country (GET drop-in)
curl -sS "https://api.socialgridapi.social/v1/info_about?username_or_id_or_url=nike&country_only=true" \
  -H "X-API-Key: $SOCIALGRID_API_KEY"

# 3. Meta Ad Library EU DSA Reach
curl -sS -X POST "https://api.socialgridapi.social/v1/ads/meta/eu-transparency" \
  -H "Authorization: Bearer $SOCIALGRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"adId":"912847561209341","country":"DE"}'

# 4. LinkedIn Company & Jobs Search
curl -sS -X POST "https://api.socialgridapi.social/v1/linkedin/company" \
  -H "Authorization: Bearer $SOCIALGRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"companySlug":"stripe"}'

# 5. Facebook Video Transcript & First-15s Hook
curl -sS -X POST "https://api.socialgridapi.social/v1/facebook/transcript" \
  -H "Authorization: Bearer $SOCIALGRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.facebook.com/watch/?v=10153231379946729"}'
```
