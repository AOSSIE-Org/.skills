# Web frontends and landing pages: WEB-01 to WEB-11

Incubating projects skip the "Mature only" items but still build with a configurable site URL and
base path, so that deploying later is a matter of configuration.

- **Favicon (WEB-01):** SVG plus `.ico` fallback, apple-touch-icon and web manifest icons, from
  `brand/`. With a base path (`/<repo>/`), check the built site, not only the dev server.
- **Metadata (WEB-02):** for each page a unique title (about 60 characters) and description (about
  155), `lang`, canonical URL, one `h1`, alt text, and a `theme-color`. Add JSON-LD
  (`SoftwareApplication` or `WebSite`) only with true values: no invented ratings.
- **Link previews (WEB-03):** `og:title`, `og:description`, `og:url`, `og:type`, `og:image` and
  `twitter:card=summary_large_image`. `og:image` must be an **absolute** URL to a PNG or JPG of
  1200×630 (SVG is not shown). Tags must be in the static HTML, because crawlers do not run
  JavaScript. The contributor checks by pasting the deployed link into Discord and LinkedIn's Post
  Inspector.
- **Footer (WEB-04):** AOSSIE's logo from
  [Info](https://github.com/AOSSIE-Org/Info/tree/main/Brand/Media%20Assets/Project%20Icons%20SVGs), at least 24 px
  high, linking to https://aossie.org, in the variant for the background. Add the repo and licence.
- **Sitemap (WEB-05, WEB-06):** generate it at build time, with absolute canonical URLs of public
  pages only. The contributor posts its URL in the
  [sitemap thread](https://discord.com/channels/1022871757289422898/1557686659930267818).
- **robots.txt (WEB-07):** crawlers read it only at the root of the domain, so it takes effect on
  `<project>.aossie.org`, not on `aossie-org.github.io/<repo>/`.
  ```
  User-agent: *
  Allow: /
  Disallow: /pr-preview/

  Sitemap: https://<project>.aossie.org/sitemap.xml
  ```
- **Deployment (WEB-08, WEB-09):** static export, deployed to GitHub Pages by a workflow. For the
  address, the contributor asks the admins on Discord; then set the custom domain in the repo's
  Pages settings (and keep the `CNAME` file, if the deployment uses a branch), set the base path to
  `/`, and update canonical URLs, sitemap and the repo's homepage.
- **Buttons (WEB-10, WEB-11):** follow the current README of
  [SocialShareButton](https://github.com/AOSSIE-Org/SocialShareButton) and
  [SupportUsButton](https://github.com/AOSSIE-Org/SupportUsButton). Ask the mentors before adding Support Us.

Also check that the site works on a phone, with the keyboard only, and in both themes if it has two.
