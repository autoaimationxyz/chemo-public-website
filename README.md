# Chemotech International website

**Design = 7ba7c25 layout (with the owner-approved 6 Dec 2026 fixes); content = final profile including PAN, bank names and auditor.** Bank account numbers and IFSC codes are withheld from the public site (owner decision, 6 Dec 2026): the About page says account details are available on request. The authoritative content source is the final company profile dated 12 November 2026. The profile supplies facts and wording, not the website's structure.

Keep the approved home hero, animated system diagram, imagery, catalogue and guidance, project/solution layouts, navigation and WhatsApp/mobile Call controls. Do not replace them with PDF cover pages, section-number labels, a PDF index or literal letter-spaced headings. The PDF itself is not uploaded or offered for download.

## Sources

- `tools/build.py`: approved page templates with profile-backed content additions.
- `tools/company.json`: company, offices, contacts, projects, PAN, banking/audit and exact approved copy for company background, mission, biographies and execution.
- `tools/products.json`: 56 families, approved scopes and main makes. Do not import extra master-list variant rows.
- `tools/solutions.json`: 36 approved solution captions and make associations.
- `tools/approved-profile-public.txt`: normalized reference text from the final profile, including the owner-approved financial and audit information.
- `tools/design-baseline.json`: hashes of every approved design asset and the system diagram. The check rejects changed, missing or unlisted assets. After an approved design change, regenerate the hashes and commit them with the change.

## Content changes within the restored design

About adds PAN/common-office wording to company facts and a Banking & Audit block (bank names, auditor, account details on request) using the existing company-facts styling. It restores full company-background paragraphs, the mission introduction and five commitments, values introduction, policy sign-off and complete biographies for the four key people. The four support-team cards, names, roles, qualifications and experience figures remain correct.

Certifications adds the PAN/date row to the existing registrations table. Solutions keeps its four disciplines, galleries and delivery chain, and adds the final profile's How We Work, six execution steps and five Why Work With Us statements inside the existing delivery section, using its existing disclosure/list styles.

Home, Products, Projects, Contact and Quote retain the approved page content and structure. Product makes, solution captions, OEM names, client names, project wording, counts, licences and contact details were compared with the final profile and did not need further corrections. See LAUNCH-REVIEW.md for the page-by-page review.

## Before every push

Start `python -m http.server 8080` in another terminal. Playwright, Chromium and axe-core are installed outside the checkout.

```sh
python tools/build.py .
python tools/content-check.py --require-private
node tools/browser-check.cjs
node tools/journey-check.cjs
node tools/accessibility-check.cjs
```

The content check requires the PAN/date, bank names and auditor facts, blocks bank account numbers and IFSC codes, checks titles, descriptions, share image and image dimensions, validates approved copy, checks unchanged design assets, rejects PDF section/index layouts and literal letter spacing, and verifies links, metadata and reproducible HTML. Browser checks retain the original system-diagram focus/pause, catalogue, mobile, form and enquiry journeys. Do not remove a check simply to make a different design pass.

Stop on any failure. Commit only intended public files, then publish source to main:

```sh
git push origin HEAD:main
```

No force-push or history revert is used. GitHub Actions runs without `--require-private` because it does not have the ignored local file. `tools/private-patterns.txt` holds the withheld bank account numbers and IFSC codes as patterns so they can never be republished. It remains local and must never be committed.

## Enquiries and hosting

The existing forms prepare email drafts; visitors must send them in their own email service. Copying has a selectable fallback. WhatsApp opens a prefilled message, and Call appears on mobile. No third-party scripts or automatic sending are added.

`main` is source. GitHub Actions publishes only the `_site` allowlist; no source branch is published directly. Canonicals, robots, sitemap and metadata use the GitHub Pages address. Custom domain and visitor analytics remain undecided. Praneel can recheck the old cached commit URL on 25 November and contact GitHub Support if superseded master-list history remains accessible.

The existing `web.schoolerp.org/chemotech-international/` site, unrelated repositories and Google Drive remain untouched.
## Publishing and a future custom domain

Pages uses GitHub Actions. `tools/publish.py` builds the `_site` artifact from an explicit page/static-asset allowlist. Internal Markdown and tools are excluded. Do not upload the entire repository to a web host. The design baseline remains enforced for every published asset.

To switch domains later, configure DNS and GitHub Pages, add the approved domain in CNAME and the publishing allowlist, and update SITE_URL in tools/build.py (robots.txt, sitemap.xml, canonicals, share tags and structured data are all generated from it). Rebuild and verify HTTPS, canonical links and redirects. This release does not add a custom domain.
