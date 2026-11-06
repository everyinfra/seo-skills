{
 "schema": "seo-ops.external.v1",
 "note": "Synthetic unit-test fixture for fictional domain acme-api.example (fictional GSC metrics and synthetic conversion counts; no real production data).",
 "sources": {
  "gsc_pages": {
   "rows": [
    {
     "page": "https://acme-api.example/en",
     "clicks": 120,
     "impressions": 500,
     "prev_clicks": 80,
     "prev_impressions": 320
    },
    {
     "page": "https://acme-api.example/es/partners/power-bi",
     "clicks": 0,
     "impressions": 420,
     "prev_clicks": 0,
     "prev_impressions": 0
    },
    {
     "page": "https://acme-api.example/en/guides",
     "clicks": 0,
     "impressions": 260,
     "prev_clicks": 0,
     "prev_impressions": 0
    },
    {
     "page": "https://acme-api.example/en/build",
     "clicks": 0,
     "impressions": 230,
     "prev_clicks": 0,
     "prev_impressions": 0
    },
    {
     "page": "https://acme-api.example/en/about",
     "clicks": 0,
     "impressions": 195,
     "prev_clicks": 0,
     "prev_impressions": 0
    },
    {
     "page": "https://acme-api.example/en/docs",
     "clicks": 0,
     "impressions": 180,
     "prev_clicks": 0,
     "prev_impressions": 0
    },
    {
     "page": "https://acme-api.example/en/alpha-api/search",
     "clicks": 0,
     "impressions": 165,
     "prev_clicks": 0,
     "prev_impressions": 10
    },
    {
     "page": "https://acme-api.example/es/blog/example-deduplication-guide",
     "clicks": 0,
     "impressions": 150,
     "prev_clicks": 0,
     "prev_impressions": 0
    },
    {
     "page": "https://acme-api.example/en/beta-api",
     "clicks": 0,
     "impressions": 140,
     "prev_clicks": 0,
     "prev_impressions": 0
    },
    {
     "page": "https://acme-api.example/en/gamma-api",
     "clicks": 0,
     "impressions": 130,
     "prev_clicks": 0,
     "prev_impressions": 40
    },
    {
     "page": "https://acme-api.example/en/delta-api",
     "clicks": 0,
     "impressions": 120,
     "prev_clicks": 0,
     "prev_impressions": 15
    }
   ]
  },
  "conversions": {
   "rows": [
    {
     "date": "2026-06-01",
     "landing": "https://acme-api.example/en",
     "channel": "organic_search",
     "signups": 4,
     "first_payers_7d": 1
    },
    {
     "date": "2026-06-01",
     "landing": "https://acme-api.example/en/docs",
     "channel": "organic_search",
     "signups": 6,
     "first_payers_7d": 2
    },
    {
     "date": "2026-06-01",
     "landing": "https://acme-api.example/en/alpha-api",
     "channel": "organic_search",
     "signups": 5,
     "first_payers_7d": 2
    },
    {
     "date": "2026-06-01",
     "landing": "https://acme-api.example/en/alpha-api/search",
     "channel": "direct",
     "signups": 4,
     "first_payers_7d": 1
    },
    {
     "date": "2026-06-01",
     "landing": "https://acme-api.example/en/beta-api",
     "channel": "ai_assistant",
     "signups": 3,
     "first_payers_7d": 1
    },
    {
     "date": "2026-06-02",
     "landing": "https://acme-api.example/en/docs",
     "channel": "direct",
     "signups": 5,
     "first_payers_7d": 2
    },
    {
     "date": "2026-06-02",
     "landing": "https://acme-api.example/en/gamma-api",
     "channel": "organic_search",
     "signups": 4,
     "first_payers_7d": 1
    },
    {
     "date": "2026-06-02",
     "landing": "https://acme-api.example/en/beta-api/detail",
     "channel": "organic_search",
     "signups": 5,
     "first_payers_7d": 2
    },
    {
     "date": "2026-06-02",
     "landing": "https://acme-api.example/en/delta-api",
     "channel": "direct",
     "signups": 3,
     "first_payers_7d": 1
    },
    {
     "date": "2026-06-03",
     "landing": "https://acme-api.example/en/docs",
     "channel": "organic_search",
     "signups": 7,
     "first_payers_7d": 3
    },
    {
     "date": "2026-06-03",
     "landing": "https://acme-api.example/en/alpha-api/search",
     "channel": "ai_assistant",
     "signups": 6,
     "first_payers_7d": 2
    },
    {
     "date": "2026-06-03",
     "landing": "https://acme-api.example/en/gamma-api",
     "channel": "direct",
     "signups": 4,
     "first_payers_7d": 1
    },
    {
     "date": "2026-06-04",
     "landing": "https://acme-api.example/en/delta-api",
     "channel": "organic_search",
     "signups": 5,
     "first_payers_7d": 2
    },
    {
     "date": "2026-06-04",
     "landing": "https://acme-api.example/en/delta-api/list",
     "channel": "organic_search",
     "signups": 4,
     "first_payers_7d": 1
    },
    {
     "date": "2026-06-04",
     "landing": "https://acme-api.example/en/docs",
     "channel": "referral",
     "signups": 3,
     "first_payers_7d": 1
    },
    {
     "date": "2026-06-05",
     "landing": "https://acme-api.example/en",
     "channel": "direct",
     "signups": 3,
     "first_payers_7d": 1
    },
    {
     "date": "2026-06-05",
     "landing": "https://acme-api.example/en/beta-api",
     "channel": "organic_search",
     "signups": 5,
     "first_payers_7d": 2
    },
    {
     "date": "2026-06-05",
     "landing": "https://acme-api.example/en/gamma-api/query",
     "channel": "ai_assistant",
     "signups": 4,
     "first_payers_7d": 1
    }
   ]
  }
 }
}
