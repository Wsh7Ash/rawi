# Data Model

The baseline schema is expressed as SQL migration placeholders and JSON
fixtures. Tables:

- `users`
- `creator_profiles`
- `shows`
- `episodes`
- `media_assets`
- `transcode_jobs`
- `rss_feeds`
- `tags`
- `playlists`
- `proposals`
- `votes`
- `moderation_cases`
- `appeal_events`
- `support_transactions_simulated`

Seed fixture keys:

- `shows`
- `episodes`
- `votes`

Every future ingestion path must record source permission, provenance,
timestamp, synthetic/public/private classification, and retention rules.
