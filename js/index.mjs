/**
 * Zero-dependency Node.js 18+ client for SocialGrid REST API v1.
 * Docs: https://socialgridapi.social/docs/
 */
export class SocialGridClient {
  constructor(apiKey = process.env.SOCIALGRID_API_KEY || "", { baseUrl = "https://api.socialgridapi.social", timeoutMs = 20000 } = {}) {
    this.apiKey = apiKey.trim();
    this.baseUrl = baseUrl.replace(/\/+$/, "");
    this.timeoutMs = timeoutMs;
  }

  async request(method, path, { params, body, auth = true } = {}) {
    const url = new URL(`${this.baseUrl}${path}`);
    if (params) {
      for (const [k, v] of Object.entries(params)) {
        if (v !== undefined && v !== null) url.searchParams.set(k, String(v));
      }
    }
    const headers = { Accept: "application/json", "User-Agent": "socialgrid-node/1.0.0" };
    if (auth) {
      if (!this.apiKey) throw new Error("Missing SOCIALGRID_API_KEY (free key at https://socialgridapi.social)");
      headers.Authorization = `Bearer ${this.apiKey}`;
    }
    if (body !== undefined) headers["Content-Type"] = "application/json";
    const res = await fetch(url, {
      method,
      headers,
      body: body !== undefined ? JSON.stringify(body) : undefined,
      signal: AbortSignal.timeout(this.timeoutMs),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(`HTTP ${res.status}: ${data.message || JSON.stringify(data)}`);
    return data;
  }

  healthz() { return this.request("GET", "/healthz", { auth: false }); }
  usage() { return this.request("GET", "/v1/usage"); }
  igProfile(target, basic) { return this.request("GET", "/v1/info", { params: { username_or_id_or_url: target, basic } }); }
  igReels(username, { includeSaves = true, includeShares = true, paginationToken } = {}) {
    return this.request("POST", "/v1/instagram/reels", { body: { username, includeSaves, includeShares, ...(paginationToken ? { pagination_token: paginationToken } : {}) } });
  }
  igAccountCountry(target, countryOnly = true) { return this.request("GET", "/v1/info_about", { params: { username_or_id_or_url: target, country_only: countryOnly } }); }
  igPosts(target, paginationToken) { return this.request("GET", "/v1/posts", { params: { username_or_id_or_url: target, pagination_token: paginationToken } }); }
  igCreatorContacts(username, { includeBioLinks = true, includeCrossPlatform = true } = {}) {
    return this.request("POST", "/v1/instagram/creator-contacts", { body: { username, includeBioLinks, includeCrossPlatform } });
  }
  metaAdsSearch(query, country = "US", limit = 20) { return this.request("POST", "/v1/ads/meta/search", { body: { query, country, limit } }); }
  metaEuTransparency(adId, country = "DE") { return this.request("POST", "/v1/ads/meta/eu-transparency", { body: { adId, country } }); }
  linkedinCompany(companySlug) { return this.request("POST", "/v1/linkedin/company", { body: { companySlug } }); }
  linkedinJobsSearch(payload) { return this.request("POST", "/v1/linkedin/jobs-search", { body: payload }); }
  linkedinAdsSearch(accountOwner, limit = 20) { return this.request("POST", "/v1/linkedin/ads-search", { body: { accountOwner, limit, enrichDetails: true } }); }
  facebookPage(page) { return this.request("POST", "/v1/facebook/page", { body: { page } }); }
  facebookTranscript(url) { return this.request("POST", "/v1/facebook/transcript", { body: { url } }); }
  facebookMarketplace(query, city) { return this.request("POST", "/v1/facebook/marketplace", { body: { query, city } }); }
}
