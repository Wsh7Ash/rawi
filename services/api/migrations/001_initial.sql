-- Initial MVP schema for Rawi
create table if not exists users (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists creator_profiles (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists shows (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists episodes (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists media_assets (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists transcode_jobs (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists rss_feeds (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists tags (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists playlists (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists proposals (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists votes (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists moderation_cases (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists appeal_events (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists support_transactions_simulated (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
