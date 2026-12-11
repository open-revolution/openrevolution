# Sign-up routes on openrevolution.net

Every email form on the site posts to the Life Itself mailer (`mailer.lifeitself.org`, code in `life-itself/crm`, `services/mailer`). There are two lists: the **Open Revolution newsletter** (mailer target `open-revolution`, single opt-in) and the **Diginomics 101 course** (mailer course `diginomics-101`, confirm by email first). State as of 2026-12-11.

```
 WHERE THE READER IS             WHAT THEY DO                 WHERE THEY LAND               WHAT EMAIL THEY GET
 ─────────────────────────────── ──────────────────────────── ───────────────────────────── ──────────────────────────────────────

 /newsletter  ─┐
 footer form  ─┼─ email ──► POST /newsletter/v1  ────────────► /thanks ─────────────────────► Welcome to Open Revolution (from Rufus)
 home page    ─┘            target=open-revolution            "You're on the list"            then: newsletter issues when sent

 /book ─► "Download PDF/ePUB"
          └► /book/download
               ├─ email ───► POST /newsletter/v1 ────────────► /book/download/thanks ──────► Welcome to Open Revolution (from Rufus)
               │             target=open-revolution            PDF + ePub buttons             then: newsletter issues
               │                                                                              planned: one pay-what-you-can ask a few
               │                                                                              weeks later (openrev-ly4.25.3)
               └─ "No thanks, just download" ─► PDF / ePub file ─────────────────────────── none

 /book ─► Amazon paperback / Kindle ─► amazon.com ───────────────────────────────────────── none from us
 /book ─► pay what you can (planned, openrev-ly4.25.2) ─► Stripe Payment Link ─► thank-you page ─► Stripe receipt

 /diginomics ─ email ─► POST /subscribe ──────────────────────► /diginomics/thanks ─────────► 1. confirm-your-address email (Day 0)
                        subscription=diginomics-101             "Check your inbox"             2. on confirm: lesson 1 within minutes
                                                                + course ePub download          3. lessons 2-7, one a day
 /diginomics/1-... ─ read on the web, no email ─────────────────────────────────────────── none
```

## What each route stores

- **Newsletter target `open-revolution`** (`/newsletter/v1`): the mailer queues the sign-up, adds the person to the Open Revolution topic in Resend and records them in Twenty, the Life Itself CRM. It accepts only `email`, `target` and `redirect`, so the stored `redirect` is the only way to tell where someone signed up: `/thanks` (newsletter, footer, home) or `/book/download/thanks` (book download).
- **Course `diginomics-101`** (`/subscribe`): the mailer sends a confirmation email; on confirm it starts the 8-email sequence (`day-0` to `day-7`, one a day) and tags the person in Twenty with source `COURSE_DIGINOMICS_101`. A course sign-up does not put the person on the newsletter.

## Counting

- Book download step: Google Analytics page views of `/book/download` (everyone who reached it) and `/book/download/thanks` (those who left an email). File downloads themselves are not counted.
- Sign-ups: in the mailer and Twenty.

## Where to change things

- Forms: `newsletter.md`, `_footer.html`, `index.md`, `book/download/index.md`, `diginomics/index.md` in this repository.
- Welcome email copy: `services/mailer/newsletters/open-revolution.json` in `life-itself/crm`.
- Course emails: `services/mailer/courses/diginomics-101/` in `life-itself/crm`.
- Any change in the mailer that sends email goes through a pull request there, then `wrangler deploy`.
