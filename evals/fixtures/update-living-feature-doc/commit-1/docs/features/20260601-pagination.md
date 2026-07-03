---
title: "Products API Pagination"
type: feature
date: 2026-06-01
author: Jane Doe + Claude (Sonnet 5)
status: active
confidence: verified
tags: [api, pagination]
related: []
---

## What This Is

Offset-based pagination for `GET /api/products` — clients page through the catalog
with `page` and `per_page` query params.

## Architecture

```mermaid
flowchart LR
    A[Client] -->|"GET /api/products?page=2&per_page=20"| B[list_products]
    B --> C["Slice PRODUCTS by page offset"]
    C --> D["JSON: items, page, per_page, total"]
%% Generated 2026-06-01 from: app.py
```

## Key Components

### list_products
- **Location:** `app.py:9`
- **Purpose:** Returns one page of the product catalog.
- **Key details:** `page` defaults to 1, `per_page` defaults to 20 and is capped at
  100 (`app.py:11`). Response includes `total` for client-side page math.

## How to Use

`GET /api/products?page=3&per_page=50` returns items 101–150.

## Known Issues

- Offset pagination skips or duplicates items if the catalog changes between page
  requests.

## Changelog

### 2026-06-01
- Initial feature doc — offset pagination with page/per_page params
