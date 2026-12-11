# Email: move from Brevo to the Life Itself mailer

Planning: brief (2026-12-09, Rufus: "switch to new crm system we have at life-itself - wire that up. send from rufus@lifeitself.org") > next: register the newsletter, then wire the forms

Done when:

- `/newsletter` has a working sign-up form that posts to the Life Itself mailer, and a test sign-up shows up in the CRM.
- The Diginomics "one lesson a day" email option runs from the mailer, or is removed from the page if the course is not moved.
- Mail goes out as Rufus Pollock from his Life Itself address.
- No Brevo or Sendinblue form is left on the site.
- Book downloads offer an optional email step (Beads `openrev-ly4.15`).

## How it splits

- **In the CRM repository** (`life-itself/crm`, its own session and its own Beads): register a newsletter with key `open-revolution` for `https://openrevolution.net`; set the sender; decide with the mailer operator guide whether the seven Diginomics lessons become a mailer email course; plan the import of existing Brevo subscribers (needs Brevo access, which the API key on this machine does not have).
- **In this repository**: replace the forms on `newsletter.md` and `diginomics/index.md` with a plain HTML form post to the mailer (scripts do not run in Flowershow Markdown, and the mailer supports a normal form post with a `redirect`), add a thank-you page, and show the consent text and privacy link the mailer returns.

Defaults taken: privacy link points to the Life Itself privacy policy, since Life Itself runs the mailer and holds the data; consent copy "Send me the Open Revolution newsletter. Unsubscribe at any time."

Tasks: Beads `openrev-ly4.9` and `openrev-ly4.15`.

All sign-up routes, as a diagram: [signup-routes.md](signup-routes.md).
