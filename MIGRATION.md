# Migration checklist: Wix → GitHub Pages

For Jeremy. Nothing here has been done; every step is yours. Work top to
bottom: the order is chosen so the site and email are never offline.

**Status:** live on https://folkloris.ch since 21 December 2026; Wix plan
cancelled (runs out 29 January 2027).

What we know (read-only DNS lookup, 2026-12-12):

| Record | Current value | Meaning |
|---|---|---|
| NS | `ns8.wixdns.net`, `ns9.wixdns.net` | **DNS is hosted at Wix** |
| A (apex) | 185.230.63.107 / .171 / .186 | Wix web servers |
| CNAME `www` | `cdn3.wixdns.net` | Wix |
| **MX** | `10 mx1.mail.hostpoint.ch`, `10 mx2.mail.hostpoint.ch` | **@folkloris.ch email is at Hostpoint**, not Wix |
| TXT | `v=spf1 redirect=spf-permissive.mail.hostpoint.ch` | SPF for Hostpoint mail |

The registrar isn't visible in public .ch whois. Find it in the Wix
dashboard (see step 3).

---

## 1. Save everything from Wix first

- [x] Media Manager downloaded (2026-12-13). Both Integra videos and both MP3s
      are on the site in `content/uploads/`; the videos were converted from
      1080p HEVC `.mov` (32–34 MB, which Chrome and Firefox can't reliably
      play) to 720p H.264 MP4 (7.6 and 9.3 MB). The full-quality `.mov`
      originals are in `reference/media-original/` (local only).
- [x] Files that were in the Media Manager but aren't on the live page are in
      `archive-unused/` (local only, with a README).
- [ ] Check for anything else at Wix: form submissions, a mailing list, other
      pages. The live site has only the one page.

## 2. Create the GitHub repository and turn on Pages

- [x] Repository created: `https://github.com/jeremy-dickson/folkloris` (public),
      GitHub Pages on, deploying from branch `main`, folder `/ (root)`.
- [ ] Add your wife as a collaborator: repository → **Settings →
      Collaborators → Add people**.
- [ ] Check the preview at `https://jeremy-dickson.github.io/folkloris/`. Paths
      use `site.baseurl`, which GitHub sets to `/folkloris` there and to
      nothing once the custom domain is set, so both addresses work.
- [ ] Recommended: **verify the domain** for your account (GitHub → your
      profile Settings → Pages → Add a verified domain) so no one else can claim
      folkloris.ch on GitHub. It asks for a TXT record; add it in step 4.
- [ ] **Not yet:** the custom domain. There is deliberately no `CNAME` file in
      the repo: with one, the preview address would redirect to folkloris.ch,
      which still shows Wix. You set it in step 5.

## 3. Decide where DNS will live after Wix

Wix hosts the DNS today, so it disappears when Wix goes. Pick one:

- **Hostpoint** (simplest if the band already has a Hostpoint account for
  the mail): Hostpoint can host the DNS zone, and the MX records are already
  theirs.
- **Cloudflare** (free DNS): fine too, but the MX/SPF records must be copied
  over exactly.

In the Wix dashboard → **Domains**, check whether the domain was **bought
through Wix** (registered at Wix) or only **connected** (registered elsewhere,
e.g. Hostpoint).

- [ ] Domain registered at: ________________

## 4. Build the new DNS zone *before* switching

At the new DNS host, create:

- [ ] **Email (critical, do this first):**
  - `MX  @  10 mx1.mail.hostpoint.ch`
  - `MX  @  10 mx2.mail.hostpoint.ch`
  - `TXT @  "v=spf1 redirect=spf-permissive.mail.hostpoint.ch"`
  - [ ] Open the full zone in Wix DNS settings and copy **every other record**
        too. The lookup above can't see records such as DKIM (`…._domainkey`),
        `autodiscover`/`autoconfig` or `_dmarc`. Missing ones break mail or
        mail-client setup.
- [ ] **GitHub Pages, apex (`folkloris.ch`):**
  - `A     @  185.199.108.153`
  - `A     @  185.199.109.153`
  - `A     @  185.199.110.153`
  - `A     @  185.199.111.153`
  - `AAAA  @  2606:50c0:8000::153`
  - `AAAA  @  2606:50c0:8001::153`
  - `AAAA  @  2606:50c0:8002::153`
  - `AAAA  @  2606:50c0:8003::153`
- [ ] **www:** `CNAME www jeremy-dickson.github.io.` (the account name,
      not the repo name)
- [ ] The GitHub domain-verification TXT record from step 2
- [ ] If using Cloudflare: set these records to **DNS only** (grey cloud) so
      GitHub can issue the HTTPS certificate.

Check these IPs against GitHub's docs on the day ("Managing a custom domain
for your GitHub Pages site"). They have been stable for years.

## 5. Switch

- [ ] If the domain **stays with its current registrar**: change the
      nameservers from `ns8/ns9.wixdns.net` to the new DNS host's.
- [ ] If the domain is **registered at Wix** and you're moving it out:
  - Wix → Domains → the domain → **Advanced → Transfer away from Wix** →
    Wix sends the **authorisation code** (transfer code) by email.
  - Start the transfer at the new registrar (e.g. Hostpoint) with that code.
    .ch transfers usually complete within hours to a day.
  - Make sure the new registrar uses the DNS zone you prepared in step 4.
- [ ] GitHub → repository → Settings → Pages → **Custom domain**:
      `folkloris.ch` → Save. GitHub commits a `CNAME` file for you; pull it
      before your next local change.
- [ ] Wait for DNS to propagate (minutes to a few hours). Check:
      `dig +short NS folkloris.ch`, `dig +short A folkloris.ch`,
      `dig +short MX folkloris.ch`
- [ ] **Send a test email to an @folkloris.ch address and reply from it.**

## 6. HTTPS

- [ ] GitHub → Settings → Pages: once the DNS check is green and the
      certificate is issued (can take up to an hour), tick **Enforce HTTPS**.
- [ ] Check `https://folkloris.ch`, `https://www.folkloris.ch` (should
      redirect) and `http://folkloris.ch` (should redirect to https).

## 7. Close Wix

- [x] **Done 2026-12-22:** Premium plan cancelled (auto-renew off). It stays
      active until **29 January 2027**, then the plan ends and Wix
      disconnects the domain from the Wix site. Nothing more is charged.
      The domain itself stays at Hostpoint and isn't affected.
- [ ] Optional, after 29 January 2027: delete the Wix site, once you're sure
      nothing is missing (its content stays saved in the Wix account until then).

## 8. Afterwards

- [ ] **Pages CMS:** install the Pages CMS GitHub App for the repository
      (sign in at https://app.pagescms.org with your GitHub account, add the
      `folkloris` repository when it asks, giving access to that one
      repository only). Open each form once and check it loads.
- [ ] Send your wife the GitHub address and [INSTRUCTIONS.md](INSTRUCTIONS.md)
      (the address is already filled in at the top).
- [ ] **Google Search Console** (search.google.com/search-console): add the
      domain `folkloris.ch` (it asks for a TXT record at the DNS host; it adds
      nothing to the site), then submit `https://folkloris.ch/sitemap.xml`.
- [ ] Check the hidden band description with Google's Rich Results Test
      (search.google.com/test/rich-results) on `https://folkloris.ch`.
- [ ] **Visitor statistics:** sign up at goatcounter.com (free, non-commercial),
      choose a code such as `folkloris`, then put it in `_config.yml` at
      `goatcounter: "folkloris"`. The counter and a one-line note in the
      footer switch on together. Statistics are at
      `https://<code>.goatcounter.com`.
