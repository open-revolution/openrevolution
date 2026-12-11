# Sign-up routes on openrevolution.net

Every email form on the site posts to the Life Itself mailer (`mailer.lifeitself.org`, code in `life-itself/crm`, `services/mailer`). There are three routes, each with its own emails: the **Open Revolution newsletter** (mailer target `open-revolution`, single opt-in), the **book** (mailer course `open-revolution-book`, no confirm step) and the **Diginomics 101 course** (mailer course `diginomics-101`, confirm by email first). State as of 2026-12-11, once the book-route changes are merged and deployed.

```
 WHERE THE READER IS             WHAT THEY DO                 WHERE THEY LAND               WHAT EMAIL THEY GET
 ─────────────────────────────── ──────────────────────────── ───────────────────────────── ──────────────────────────────────────

 /newsletter  ─┐
 footer form  ─┼─ email ──► POST /newsletter/v1  ────────────► /thanks ─────────────────────► Welcome to Open Revolution (from Rufus)
 home page    ─┘            target=open-revolution            "You're on the list"            then: newsletter issues when sent

 /book ─► "Download PDF/ePUB"
          └► /book/download (email required)
               └─ email ───► POST /subscribe ────────────────► /book/download/thanks ──────► 1. at once: PDF, ePub, read online,
                             subscription=open-revolution-book "Check your inbox"              pay what you want now (Stripe link)
                                                                                              2. day 30: the one reminder to pay
                                                                                              then nothing: not on the newsletter
                                                                                              (the emails link to /newsletter)

 /book ─► Amazon paperback / Kindle ─► amazon.com ───────────────────────────────────────── none from us
 /book ─► pay what you can ─► Stripe Payment Link ─► Stripe thank-you message ──────────────── Stripe receipt only

 /diginomics ─ email ─► POST /subscribe ──────────────────────► /diginomics/thanks ─────────► 1. confirm-your-address email
                        subscription=diginomics-101             "Check your inbox"             2. on confirm: Day 0 within minutes
                                                                + course ePub download            (points to the book and the site)
                                                                                              3. lessons 1-7, one a day
                                                                                              also on confirm: added to the
                                                                                              newsletter (no second welcome)
 /diginomics/1-... ─ read on the web, no email ─────────────────────────────────────────── none
```

## Other ways in

- **Contact addresses:** `hello@openrevolution.net` (About page) and `rufus@openrevolution.net` (Press page) go to Google Workspace mail.
- **Unconfirmed Diginomics sign-ups:** the mailer sends one "Still want Diginomics 101?" reminder two days later.
- **Old Brevo lists:** the old Brevo newsletter and Diginomics subscribers have not been brought over (openrev-ly4.9).
- **Stripe payers:** get Stripe's receipt only and are not added to the CRM.

## What each route stores

- **Newsletter target `open-revolution`** (`/newsletter/v1`): the mailer queues the sign-up, adds the person to the Open Revolution topic in Resend and records them in Twenty, the Life Itself CRM. The stored `redirect` shows where someone signed up.
- **Course `open-revolution-book`** (`/subscribe`): no confirm step, because the first email holds the download links. The mailer records the reader as active and sends email 1 within minutes, then email 2 thirty days later. Not tagged in Twenty yet (needs a new source option there first).
- **Course `diginomics-101`** (`/subscribe`): the mailer sends a confirmation email; on confirm it starts the 8-email sequence (`day-0` to `day-7`, one a day), tags the person in Twenty with source `COURSE_DIGINOMICS_101`, and adds them to the newsletter target `open-revolution` without sending the newsletter welcome.

## Counting

- Book: Google Analytics page views of `/book/download` (everyone who reached it) and `/book/download/thanks` (those who left an email); in the mailer, readers of course `open-revolution-book`.
- Sign-ups: in the mailer and Twenty.

## Where to change things

- Forms: `newsletter.md`, `_footer.html`, `index.md`, `book/download/index.md`, `diginomics/index.md` in this repository.
- Newsletter welcome copy: `services/mailer/newsletters/open-revolution.json` in `life-itself/crm`.
- Book emails: `services/mailer/courses/open-revolution-book/` in `life-itself/crm`.
- Course emails: `services/mailer/courses/diginomics-101/` in `life-itself/crm`.
- Any change in the mailer that sends email goes through a pull request there, then `wrangler deploy`.
