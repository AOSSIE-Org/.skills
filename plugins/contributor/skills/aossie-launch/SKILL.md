---
name: aossie-launch
description: Plan the launch of an AOSSIE project and draft its announcements (blog post, video outline, X, LinkedIn, Product Hunt, Hacker News, BetaList, r/SideProject, Discord) for the contributor to edit and post. Use when asked to announce, launch, promote or market an AOSSIE project, to write a launch post or blog post for it, or to get its first users.
---

# Launching a project

Covers LAUNCH-01 to LAUNCH-11 in
[Info/ProjectRequirements.md](https://github.com/AOSSIE-Org/Info/blob/main/ProjectRequirements.md).

**You draft; the contributor rewrites, decides and posts.** Never post, message anyone or create
accounts, even if you have the tools for it.

## 1. Is it ready?

A launch gets people's attention once. Run `aossie-project-check` first. If Release items are open,
say so, and recommend finishing them. At least: a stranger can use it within a minute, the README
is right, and there is a way to report problems.

## 2. Agree on the message

Ask, or find in the project, and write down in a few lines:

- who it is for, and what problem they have today;
- what it does, in one sentence without jargon;
- what makes it different (e.g. free software, data stays on the device, no account);
- what it does not do yet;
- why the contributor built it: only they can tell, and it is what people like to read.

Use only facts. No invented users, numbers, quotes or comparisons, and no "revolutionary" or
"seamless".

## 3. Plan the order

Spread the launch over days, so that feedback from one place improves the next, and the contributor
can be there to answer.

| Step | Where | Notes |
|------|-------|-------|
| 1 | Video (LAUNCH-04), blog post (LAUNCH-03) | Everything else links to them. Follow the [video guide](https://github.com/AOSSIE-Org/Info/blob/main/Guides/Videos.md); ask the admins on Discord to upload to AOSSIE's YouTube channel |
| 2 | People likely to use it (LAUNCH-01) | A few personal messages and relevant clubs, not mass mailing |
| 3 | X and LinkedIn (LAUNCH-02, 09, 10) | [Social media guidelines](https://github.com/AOSSIE-Org/Info/blob/main/Brand/Brand.md#social-media-posts): always an image, GIF or video; tag AOSSIE; one good short post |
| 4 | BetaList, r/SideProject (LAUNCH-07, 08) | BetaList is for products that are new, so go there early |
| 5 | Hacker News, Product Hunt (LAUNCH-05, 06) | When the contributor has the whole day free to answer |
| Always | AOSSIE's Discord (LAUNCH-11) | Share each announcement in the project's channel |

## 4. Check each site's rules before drafting

Rules change, so read the current ones and tell the contributor what matters. Follow them even where
they make a requirement impossible; then mark it "Not applicable" with the reason.

- **Hacker News** ([Show HN](https://news.ycombinator.com/showhn.html),
  [guidelines](https://news.ycombinator.com/newsguidelines.html)): title "Show HN: <name> – <what it
  is>", linking to something people can try without signing up, not to a landing page. The
  contributor must have worked on it personally and be there to discuss it. Quickly generated
  projects are not welcome. **Never ask anyone, on Discord either, to upvote or comment.** When
  sharing the link on Discord, do not add such a request. The contributor writes the post and all
  comments in their own words.
- **Product Hunt, BetaList, r/SideProject:** check rules on self-promotion, on asking for votes, and
  on AI-written text. If you cannot read them, ask the contributor to.
- **X and LinkedIn:** asking our community to like and reshare is fine.

## 5. Draft

- Write for each place separately; do not paste one text everywhere.
- **Blog post:** for end users, 400 to 800 words: the problem, a walk through the project with real
  screenshots, how to start, limits, how to give feedback. It appears on the blog of a community
  member, under the name of the person who wrote it.
- Mark with `[YOU: ...]` whatever only the contributor can write (motivation, experience, opinions),
  instead of making it up.
- Keep it short, and say that it is free software by AOSSIE, with a link to the repo.

## 6. Afterwards

Record the links in `ProjectStatus.md`. Help to turn feedback into issues that the contributor has
confirmed, and to answer honestly, including "we don't support that yet".
