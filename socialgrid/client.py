"""Zero-dependency synchronous Python client for SocialGrid REST API v1.

Docs: https://socialgridapi.social/docs/
OpenAPI: https://socialgridapi.social/openapi.json
"""
from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any


class SocialGridError(RuntimeError):
    def __init__(self, status: int, code: str, message: str, payload: Any = None):
        super().__init__(f"HTTP {status} ({code}): {message}")
        self.status = status
        self.code = code
        self.payload = payload


class SocialGridClient:
    """Thin, zero-dependency REST client for https://api.socialgridapi.social."""

    DEFAULT_BASE_URL = "https://api.socialgridapi.social"

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 20.0,
        max_retries: int = 2,
    ) -> None:
        self.api_key = (api_key or os.environ.get("SOCIALGRID_API_KEY") or "").strip()
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.max_retries = max_retries

    def request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        body: dict[str, Any] | None = None,
        auth: bool = True,
    ) -> dict[str, Any]:
        url = f"{self.base_url}{path}"
        if params:
            clean = {k: ("true" if v is True else "false" if v is False else str(v)) for k, v in params.items() if v is not None}
            if clean:
                url = f"{url}?{urllib.parse.urlencode(clean)}"

        headers = {
            "Accept": "application/json",
            "User-Agent": "socialgrid-python/1.0.0",
        }
        if auth:
            if not self.api_key:
                raise SocialGridError(401, "missing_api_key", "Pass api_key or set SOCIALGRID_API_KEY (free key at https://socialgridapi.social)")
            headers["Authorization"] = f"Bearer {self.api_key}"

        data: bytes | None = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            data = json.dumps(body).encode("utf-8")

        attempt = 0
        while True:
            req = urllib.request.Request(url, data=data, method=method.upper(), headers=headers)
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    raw = resp.read().decode("utf-8")
                    return json.loads(raw) if raw else {"ok": True}
            except urllib.error.HTTPError as exc:
                raw = exc.read().decode("utf-8", errors="replace")
                try:
                    parsed = json.loads(raw)
                except Exception:
                    parsed = {"message": raw}
                if exc.code in (429, 502, 503) and attempt < self.max_retries:
                    attempt += 1
                    time.sleep(0.5 * attempt)
                    continue
                raise SocialGridError(
                    exc.code,
                    str(parsed.get("code") or "http_error"),
                    str(parsed.get("message") or exc.reason),
                    parsed,
                ) from exc

    # --- Utility (Free, unbilled) ---
    def healthz(self) -> dict[str, Any]:
        return self.request("GET", "/healthz", auth=False)

    def usage(self) -> dict[str, Any]:
        return self.request("GET", "/v1/usage")

    def catalog(self) -> dict[str, Any]:
        return self.request("GET", "/v1/catalog")

    # --- Instagram (13 core resources) ---
    def ig_profile(self, username_or_id_or_url: str, *, basic: bool | None = None) -> dict[str, Any]:
        return self.request("GET", "/v1/info", params={"username_or_id_or_url": username_or_id_or_url, "basic": basic})

    def ig_posts(self, username_or_id_or_url: str, *, pagination_token: str | None = None, basic: bool | None = None) -> dict[str, Any]:
        return self.request("GET", "/v1/posts", params={"username_or_id_or_url": username_or_id_or_url, "pagination_token": pagination_token, "basic": basic})

    def ig_reels(self, username: str, *, include_saves: bool = True, include_shares: bool = True, pagination_token: str | None = None) -> dict[str, Any]:
        payload: dict[str, Any] = {"username": username, "includeSaves": include_saves, "includeShares": include_shares}
        if pagination_token:
            payload["pagination_token"] = pagination_token
        return self.request("POST", "/v1/instagram/reels", body=payload)

    def ig_post_info(self, code_or_id_or_url: str) -> dict[str, Any]:
        return self.request("GET", "/v1/post_info", params={"code_or_id_or_url": code_or_id_or_url})

    def ig_account_country(self, username_or_id_or_url: str, *, country_only: bool = True) -> dict[str, Any]:
        return self.request("GET", "/v1/info_about", params={"username_or_id_or_url": username_or_id_or_url, "country_only": country_only})

    def ig_comments(self, code_or_id_or_url: str, *, pagination_token: str | None = None) -> dict[str, Any]:
        return self.request("GET", "/v1/comments", params={"code_or_id_or_url": code_or_id_or_url, "pagination_token": pagination_token})

    def ig_stories(self, username_or_id_or_url: str) -> dict[str, Any]:
        return self.request("GET", "/v1/stories", params={"username_or_id_or_url": username_or_id_or_url})

    def ig_highlights(self, username_or_id_or_url: str) -> dict[str, Any]:
        return self.request("GET", "/v1/highlights", params={"username_or_id_or_url": username_or_id_or_url})

    def ig_followers(self, username_or_id_or_url: str, *, pagination_token: str | None = None) -> dict[str, Any]:
        return self.request("GET", "/v1/followers", params={"username_or_id_or_url": username_or_id_or_url, "pagination_token": pagination_token})

    def ig_tagged(self, username_or_id_or_url: str, *, pagination_token: str | None = None) -> dict[str, Any]:
        return self.request("GET", "/v1/tagged", params={"username_or_id_or_url": username_or_id_or_url, "pagination_token": pagination_token})

    def ig_similar_accounts(self, username_or_id_or_url: str) -> dict[str, Any]:
        return self.request("GET", "/v1/similar_accounts", params={"username_or_id_or_url": username_or_id_or_url})

    def ig_search_posts(self, query: str, **kwargs: Any) -> dict[str, Any]:
        return self.request("POST", "/v1/instagram/search-posts", body={"query": query, **kwargs})

    def ig_creator_contacts(self, username: str, *, include_bio_links: bool = True, include_cross_platform: bool = True) -> dict[str, Any]:
        return self.request(
            "POST",
            "/v1/instagram/creator-contacts",
            body={"username": username, "includeBioLinks": include_bio_links, "includeCrossPlatform": include_cross_platform},
        )

    # --- Meta Ad Library ---
    def meta_ads_search(self, query: str, *, country: str = "US", limit: int = 20, **kwargs: Any) -> dict[str, Any]:
        return self.request("POST", "/v1/ads/meta/search", body={"query": query, "country": country, "limit": limit, **kwargs})

    def meta_eu_transparency(self, ad_id: str, *, country: str = "DE") -> dict[str, Any]:
        return self.request("POST", "/v1/ads/meta/eu-transparency", body={"adId": ad_id, "country": country})

    def meta_page_transparency(self, page_id: str) -> dict[str, Any]:
        return self.request("POST", "/v1/ads/meta/page-transparency", body={"pageId": page_id})

    def meta_branded_content(self, query: str, *, platform: str = "instagram", days: int = 30) -> dict[str, Any]:
        return self.request("POST", "/v1/ads/meta/branded-content", body={"query": query, "platform": platform, "days": days})

    def meta_landing_page(self, url: str) -> dict[str, Any]:
        return self.request("POST", "/v1/ads/meta/landing-page", body={"url": url})

    # --- LinkedIn ---
    def linkedin_company(self, company_slug: str) -> dict[str, Any]:
        return self.request("POST", "/v1/linkedin/company", body={"companySlug": company_slug})

    def linkedin_company_posts(self, company_slug: str, *, limit: int = 10) -> dict[str, Any]:
        return self.request("POST", "/v1/linkedin/company-posts", body={"companySlug": company_slug, "limit": limit})

    def linkedin_profile(self, username: str) -> dict[str, Any]:
        return self.request("POST", "/v1/linkedin/profile", body={"username": username})

    def linkedin_jobs_search(self, keywords: str, *, location: str | None = None, company_id: str | None = None, work_type: str | None = None, time_range: str | None = None) -> dict[str, Any]:
        body = {k: v for k, v in {"keywords": keywords, "location": location, "companyId": company_id, "workType": work_type, "timeRange": time_range}.items() if v is not None}
        return self.request("POST", "/v1/linkedin/jobs-search", body=body)

    def linkedin_job_detail(self, job_id: str) -> dict[str, Any]:
        return self.request("POST", "/v1/linkedin/job-detail", body={"jobId": job_id})

    def linkedin_people_search(self, title: str, *, company: str | None = None, limit: int = 15) -> dict[str, Any]:
        body = {k: v for k, v in {"title": title, "company": company, "limit": limit}.items() if v is not None}
        return self.request("POST", "/v1/linkedin/people-search", body=body)

    def linkedin_ads_search(self, account_owner: str, *, limit: int = 20, enrich_details: bool = True) -> dict[str, Any]:
        return self.request("POST", "/v1/linkedin/ads-search", body={"accountOwner": account_owner, "limit": limit, "enrichDetails": enrich_details})

    # --- Facebook ---
    def facebook_page(self, page: str) -> dict[str, Any]:
        return self.request("POST", "/v1/facebook/page", body={"page": page})

    def facebook_videos(self, page: str, *, limit: int = 12) -> dict[str, Any]:
        return self.request("POST", "/v1/facebook/videos", body={"page": page, "limit": limit})

    def facebook_transcript(self, url: str) -> dict[str, Any]:
        return self.request("POST", "/v1/facebook/transcript", body={"url": url})

    def facebook_reviews(self, page: str, *, limit: int = 20) -> dict[str, Any]:
        return self.request("POST", "/v1/facebook/reviews", body={"page": page, "limit": limit})

    def facebook_events(self, page: str, *, limit: int = 20) -> dict[str, Any]:
        return self.request("POST", "/v1/facebook/events", body={"page": page, "limit": limit})

    def facebook_marketplace(self, query: str, *, city: str) -> dict[str, Any]:
        return self.request("POST", "/v1/facebook/marketplace", body={"query": query, "city": city})
