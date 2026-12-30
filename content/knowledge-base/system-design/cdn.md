---
title: "Content delivery networks (CDN)"
section: traffic
order: 2
summary: "Pages, images and downloads load slowly for customers far from your servers, and your servers spend their time sending the same files over and over."
updated: 2026-12-28
---

## Signs you have it

- Slow page loads in some countries but not others
- Most traffic is images, scripts or video
- Bandwidth bills keep rising

## The fix

Serve static files (images, CSS, JavaScript, video) from a CDN, a network of servers around the world that keeps copies close to your users. Your own servers only handle the requests that really need them.

## What to watch out for

- Visitors may see an old version after you deploy. Give files versioned names (app.3f2a.js) so new releases are picked up immediately.
- Never cache personalised pages (accounts, carts) for everyone, or one customer may see another's data.
- A CDN speeds up delivery, not a slow application. Fix slow pages at the source too.
