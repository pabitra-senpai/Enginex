---
name: enginex-platform-web
description: Web engineering facts and practices for sites and web apps - Next.js (App Router and Pages Router), React, TypeScript, server versus client components, routing, data fetching, forms and server actions, environment variables, SEO and metadata, accessibility, Core Web Vitals, API routes, deployment to Vercel, Render, or static hosting such as GitHub Pages. Use for any website, dashboard, admin panel, landing page, PWA, or web frontend work, in combination with the universal enginex skills.
---

# Enginex Platform: Web

Platform-specific layer. Framework behavior changes between major versions, so confirm against the project's installed versions and current documentation. Do not assume App Router conventions apply to a Pages Router project, or the reverse.

## First, inspect

- Framework and version, router type, rendering mode (static, server, edge), TypeScript strictness, styling approach, state and data libraries.
- `next.config`, environment files, middleware, deployment config, and the `scripts` in `package.json`.
- Where authentication lives and how API routes or server functions are organized.

## Next.js and React essentials

- **Server and client boundary:** In App Router projects, components are server components by default. Add the client directive only to components that need state, effects, or browser APIs, and keep those components small and low in the tree. Never import server-only code (secrets, database clients) into client components.
- **Data fetching:** Fetch on the server where possible. Know the framework's caching and revalidation behavior for the installed version, because defaults have changed between releases. Set caching deliberately for user-specific data.
- **Mutations:** Validate all input on the server in route handlers or server actions. Treat them as public endpoints that need authentication and authorization.
- **Environment variables:** Only variables that are explicitly marked public are exposed to the browser. Everything else stays server-side. Never put secrets in public variables.
- **Routing:** Use the framework's file conventions for layouts, loading states, error boundaries, and not-found pages. Provide each so that users never see a blank or raw error screen.
- **TypeScript:** Keep strict mode on. Type API boundaries with runtime validation (a schema library) since types vanish at runtime. Avoid `any` and unchecked casts.
- **React rules:** Keep render pure. Effects synchronize with external systems and are not for deriving state. Give list items stable keys. Clean up subscriptions and timers.

## Performance (Core Web Vitals)

- Largest content render: optimize the hero image or text, preload critical resources, avoid render-blocking scripts.
- Interaction responsiveness: keep main-thread tasks short, defer non-critical scripts, avoid large synchronous work in handlers.
- Layout stability: reserve space for images, embeds, and async content. Use size attributes or aspect ratios.
- Use the framework's image and font optimization. Serve correctly sized, modern-format images.
- Split bundles by route. Audit third-party scripts and heavy libraries with a bundle analyzer.
- Cache static assets with long lifetimes and fingerprinted filenames.

## SEO and metadata

- Unique title and description per page, canonical URLs, correct heading structure, semantic HTML, and descriptive link text.
- Social preview metadata for shareable pages.
- Sitemap and robots rules appropriate to the site.
- Server-rendered or pre-rendered content for pages that must be indexed.

## Security for web

- Escape output. Avoid raw HTML injection APIs unless the content is sanitized with a maintained library.
- Cookies for sessions use secure, HTTP-only, and same-site attributes. Protect state-changing requests against cross-site request forgery.
- Configure security headers and a content security policy suited to the app.
- Configure cross-origin rules narrowly. Never combine wildcard origins with credentials.
- Rate limit authentication and expensive endpoints. See `enginex-security`.

## Deployment targets

- **Vercel:** Serverless and edge functions have execution time, memory, and size limits that depend on plan and runtime. Check current limits. No persistent local disk. Configure environment variables per environment.
- **Render and similar hosts:** Free instances may sleep when idle and may have ephemeral disks, which affects cold start time and local-file storage. Keep durable state in an external database or object store. Check current plan limits.
- **GitHub Pages and static hosting:** Static output only. No server code. Handle the base path if the site is served from a sub-path, and check how client-side routing and fallback pages work on the host.
- For any host: build commands, output directory, Node version, and environment variables must be documented.

## Accessibility and UX

Follow `enginex-frontend-ux`. For the web in particular: semantic elements before ARIA, keyboard operability, visible focus, form labels, skip links, and testing with a screen reader and keyboard only.

## Web-specific mistakes

- Marking large trees as client components unnecessarily.
- Secrets leaking into public environment variables or client bundles.
- Trusting client-side validation.
- Fetching in effects on the client what the server could have rendered.
- Layout shift from unsized images and late-loading fonts.
- Forgetting loading, error, and empty states on routes.
- Assuming the dev server behavior matches production. Always test the production build.
