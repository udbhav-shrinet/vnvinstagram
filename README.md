# VNV Instagram Dashboard (vnvinstagram) 🌿📊

> **Instagram Primitive Intelligence, Temporal Cadence & Performance Dashboard for VNV • Value Network Ventures (@valuenetworkventures)**

VNV Instagram Dashboard is a specialized creator analytics and primitive intelligence engine built for **VNV • Value Network Ventures** (`@valuenetworkventures`). It ingests authentic live timeline data directly from Instagram using reverse-engineered GraphQL queries and Instagram snowflake ID decoders, computing statistical primitives, temporal cadences, lexical distributions, content segmentation, and Google TimesFM trend velocity forecasts across 370+ posts.

---

## ✨ Features & Primitives

- **370+ Authentic Posts Tracked**: Full historical and recent post catalog for `@valuenetworkventures` covering agroforestry, climate finance, farmer stories, and carbon reduction initiatives.
- **Reverse-Engineered GraphQL Pipeline**: Fast, direct extraction bypassing authentication roadblocks and rate-limits (`scripts/fetch_pluc_instagram.py`).
- **Precision Snowflake Timestamp Alignment**: Maps Instagram shortcodes and object IDs directly to exact UTC and IST (`Asia/Kolkata`) publishing moments.
- **Meta Instagram SEO & Explore Engine**: Real-time evaluation of posts against Meta's ranking factors (front-loaded hooks under 125 chars, 3–5 optimal niche tags, in-caption placement).
- **Google TimesFM Trend Velocity Forecaster**: Autoregressive forecasting classifying topics into `PEAKING`, `BURNING OUT`, `BREAKOUT`, and `SUSTAINED` states.
- **Interactive Multi-View TUI/Web Workspace**:
  - **Visuals**: Timeline velocity, format yields, interaction compositions, and seasonality.
  - **Leaderboards**: Top-performing reels by views, engagement, comments, and shares.
  - **Master Table**: Paginated 50-row catalog with sorting, media type badges, and deep post inspection.
  - **Reports**: Executive tier segmentation (Viral, Core, Hidden Gems) and publication cadence.
  - **Audio Directory**: Sonic footprint, original farmer voice tracks, and trending audio multipliers.
  - **Trends**: TimesFM phase-space, decay curves, and demand vs supply matrices.
  - **Meta SEO**: Live caption auditor scoring drafts and published posts against Meta's search guidelines.

---

## 🏛 Architecture

```
vnvinstagram/
├── app.js                       # Frontend state, Chart.js instances, and dynamic renderers
├── chart.umd.min.js             # Standalone Chart.js bundle
├── index.html                   # Dashboard shell and component viewports
├── package.json                 # npm scripts & metadata
├── server.js                    # Node.js serverless backend & static asset provider
├── vercel.json                  # Vercel deployment configuration
├── vnv_logo.png                 # VNV brand logo
├── vnv_instagram_data.csv       # Flattened CSV export of all 370+ posts
├── data/
│   ├── instagram.json           # Canonical store with @valuenetworkventures posts
│   └── trends.json              # TimesFM trend velocity and search clusters
├── lib/
│   └── primitives.js            # Statistical primitives, SEO metrics, and math kernels
├── public/                      # Static mirror for Vercel and CDN deployment
│   ├── app.js
│   ├── index.html
│   ├── vnv_logo.png
│   └── data/
├── scripts/
│   ├── fetch_pluc_instagram.py  # Instagram reverse-engineered GraphQL harvester
│   └── timesfm_trend_velocity.py# TimesFM autoregressive velocity calculator
└── test/
    └── primitives.test.js       # Assertion test suite (14 passes)
```

---

## 🧪 Testing & Local Development

```bash
# Install dependencies
npm install

# Run assertion suite
npm test

# Harvest/refresh live Instagram data for @valuenetworkventures
npm run harvest

# Start local server
npm start
```

---

## 📜 License
MIT © [Udbhav Shrinet](https://github.com/udbhav-shrinet)
