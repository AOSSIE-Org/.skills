# Next.js & React standards

- **Static export first.** `output: 'export'`, App Router, no API routes or server actions unless the
  project already has a justified backend. Pages must build to static HTML for GitHub Pages.
- **Client-side data.** Fetch user data on the client and store it locally (IndexedDB/localStorage).
  Server Components are fine for static content rendered at build time.
- **i18n** (if the project uses `next-intl`): put pages under `src/app/[locale]/`, `await params`,
  call `setRequestLocale`, export `generateStaticParams`, and import navigation helpers from the
  project's `i18n/navigation.ts`.
- **Components** small and reusable in `components/`; prefer hooks and Context over global stores.
- **Styling** with Tailwind CSS and the project's semantic theme tokens; no ad-hoc `dark:` colours
  if the project defines tokens.
- **Brand:** Inter font; AOSSIE colours Golden Wallet `#FFCD00` and Baggy Green `#00843D`.
