# Google Ad Grant log — Save One Person Inc. (684-224-8625)

Free Google Ad Grant ($10,000/month, max ~$329/day). Account time zone: Mountain (GMT-7).
Never touch "Save One Person - Paid" (115-266-7527).

## What's live (as of 2026-11-16 run)

| Campaign | ID | Budget/day | Bidding | Status |
|---|---|---|---|---|
| Help William Find a Kidney Donor | 24463868763 | $120 | Maximize clicks, $2 max CPC | Eligible (Learning) — built 2026-11-16 |
| Holiday Gifts That Give Back | 24463780497 | $100 (was $150) | Maximize clicks, $2 max CPC | Pending — ads still under review |
| Save One Person- Organ Donation | ? | $30 (was $329) | — | Eligible, 6/20 ads disapproved, 0 impressions this month |
| Save One Person- Branded | ? | $15 (was $329) | — | Eligible, 0 impressions this month |
| Campaign_P-Max_save1person | ? | $200 | Max conversions | **Paused 2026-11-16** (P-Max, conversion tracking incomplete, 2 impr/month) |

Total enabled daily budget: **$265/day** (room for ~$64 "Donate to Save a Life").
All other campaigns are Paused / Removed / Ended (old 2020 Spanish campaigns, Target CPA copies, NYC, Blog, Success Stories, Urgent Requests, App).

### William campaign detail (United States, Google Search only, phrase match)
6 ad groups × 2 responsive search ads (15 headlines, 4 descriptions) -> /urgent-requests/help-william-find-a-living-kidney-donor
- Become a Living Kidney Donor — kw: how to become a living donor, become a living donor, living donor for a child, give a kidney to a child, donating a kidney while alive, pediatric living donor…
- Child Needs a Kidney — kw: child needs kidney transplant, toddler needs kidney, pediatric kidney transplant donor, child on dialysis, pediatric kidney failure…
- Kidney Donor Needed — kw: living donor needed, kidney transplant donor needed, need a living donor, find a living donor…
- Am I a Match - Testing — kw: living donor requirements, living donor blood type, who can be a living donor, can i be a living donor, blood type o donor…
- Share William's Story — kw: help a child find a donor, share a donor story, help a sick child, living donor stories, transplant stories…
- Madisyn Shipman Supports William — kw: madisyn shipman, madisyn shipman kidney/william/charity/news (Google accepted)
- 55 keywords total. Sitelinks (campaign level, pending review): How Living Donation Works (/become-a-donor), Donate to Save a Life (/donate), As Seen on TV (/media), Other Urgent Requests (/urgent-requests), Success Stories (/success-stories).
- Added 2026-11-16 run 2: Pediatric Dialysis, Living Donation Facts, Help a Sick Child, Kansas City Living Donor (KU Med) — 4 more ad groups, 8 more RSAs, 26 more kw. **Now 10 ad groups / 20 ads / ~81 keywords.**
- Holiday campaign also got ad group "William - Gift of Life" (8 kw like gift of life christmas, help a sick child this christmas; 2 RSAs -> William page).

### Policy lessons
- Google's "Inappropriate content" policy **blocks keywords containing "kidney donor", "kidney donation", "donate a kidney", "organ donation"** (28 rejected 2026-11-16). Use "living donor", "transplant donor", "kidney transplant", "give a kidney" phrasing instead. Ad text with "Kidney Donor" passed upload (some ads still under review — watch for disapprovals).
- Earlier: "organ donor awareness shirts" rejected (organ + product). Never pair organ/kidney with buy/sell/pay/products.
- Bulk upload (Tools > Bulk actions > Uploads) works: inject a CSV into the hidden `input[type=file][accept^=".csv"]` via JS DataTransfer. New campaign rows need "EU political ads" = No; rows for an existing campaign may need "Campaign ID". Bulk "Campaign Status: Paused" on P-Max did NOT work (paused in UI instead). After Apply, uploads that add ADS show "N verification required": click **Verify** on that row (may trigger "Confirm it's you" → Confirm with a passkey) — only then are the ads created. Campaign negatives via bulk: Criterion Type "Campaign negative phrase" is invalid — add negatives in the UI instead.

## Daily numbers
| Date (acct tz) | Spend | Impr | Clicks | CTR | Notes |
|---|---|---|---|---|---|
| Nov 1–15 MTD | $0.00 | 2 | 0 | — | Holiday ads still in review; William launched late Nov 15 |

## Change log
- 2026-11-17 (growth task): In "SOP Grant - Living Kidney Donors" (24477469576) added ad group "Myth vs Fact - Living Donation" (203680808313): 12 phrase kw, 2 RSAs → /living-kidney-donation-myths-facts. Both ads Eligible. Campaign is Max conversions with incomplete conversion tracking → Eligible (Limited), 0 impr. "Save One Person- Organ Donation" now shows Paused (some ads disapproved). Note: keyword with >10 words is rejected by Google.
- 2026-11-15: Built "Holiday Gifts That Give Back" (27 kw, 1 RSA, 4 sitelinks).
- 2026-11-16 (run 2, Lauren asked to run overnight): +4 William ad groups (8 ads). Verified holiday "William - Gift of Life" 2 ads (they had not been created in run 1). Passkey check passed.
- 2026-11-16 (run 1): Built William campaign ($120/day, 6 ad groups, 12 RSAs, 55 kw, 5 sitelinks). Added William ad group to Holiday. Holiday budget $150→$100, Organ Donation $329→$30, Branded $329→$15. Paused P-Max ($200).

## To-do (next runs)
1. Check William + Holiday ads/sitelinks finished review; fix any disapprovals.
2. Holiday campaign has only 2 ad groups now? (main + William) — confirm ≥2 ads per ad group (main group has only 1 RSA → add a 2nd).
3. Build "Donate to Save a Life" (~$64/day) -> /donate, with a William ad group.
4. Investigate why Organ Donation & Branded get 0 impressions; fix 6 disapproved ads or pause.
5. Build "Urgent Requests (other patients)" and "Lauren's books" campaigns (rebalance budget).
6. Conversion tracking (Donate click, Shop purchase, Share William, sign-up) then consider Maximize conversions.
7. Add William campaign negatives in UI (blood drive, plasma, red cross, for sale, black market, price, jobs).
8. Daily: search terms, negatives, CTR ≥5%, pause QS 1–2 keywords.

## 2026-11-17: ACCOUNT DEACTIVATED (Website policy) — reactivation requested
- 3:16pm ET Google email: Ad Grants account 684-224-8625 deactivated for not complying with the Website policy. Account is now READ-ONLY (can't edit campaigns).
- Likely cause: homepage had big Go Bless Yourself tee + book sale sections, Shop in top nav, and the "Holiday Gifts That Give Back" campaign pointed to the gifts page.
- Website fixes (live): removed tee/book sections from homepage; Shop tab renamed "Gifts That Give" (Lauren wants it in the top menu); shop page now has "How the shop supports our mission" (proceeds go to Save One Person, confirmed by Lauren). Broken-link check: 142 sitemap pages + 163 internal links, none broken. Google tag AW-599305263 verified loading on live site.
- 4:46pm ET: submitted "Request to reactivate a Google Ad Grant account" (support.google.com/nonprofits/contact/Request_for_reactivation_cases_2) with Lauren's OK, and ticked (with her OK) the one-time approval for the Ad Grants team to make compliance changes within 5 business days. Contact: save1person1@gmail.com.
- Until Google replies: DO NOT edit the account (changes may be lost while Google specialists work). Never point grant ads to /shop, /meaningful-holiday-gifts or product pages again. When reactivated: pause/remove "Holiday Gifts That Give Back", then build "Donate to Save a Life" -> /donate, CTR work, fix disapprovals.

## 2026-11-18: Google Ad Grants support replied (case 7-9611000041369)
- 8:57am ET email from googlegrants-support@google.com (agent "Taqdees"): account 684-224-8625 is deactivated for the **Account management policy** (support.google.com/nonprofits/answer/117827) — not only Website policy. Tip: start with Maximize clicks, switch to Maximize conversions once there's conversion data.
- Google's ask: **"Once the account is compliant with the policies, please reply back to this email"** — then they'll restore the $329/day limit. So Google is NOT fixing it for us; we must fix, then reply on that thread.
- Ads UI check (read only): red banner still "deactivated for not complying with Google Ad Grants' Website policy"; diagnostics "Account is suspended". Nov 1–18: 2 impr, 0 clicks, $0. Second notice: "Improve account security" (not touched).
- No changes made. Asked Lauren for OK to (1) fix the account to Account-management rules and (2) then send the reply to Google.
- Fix list (when OK'd): pause "Holiday Gifts That Give Back" (points to gifts/shop); pause "SOP Grant - Living Kidney Donors" or switch to Maximize clicks (Max conversions without working conversion tracking); pause "Save One Person- Organ Donation" (disapprovals) if not fixable; make sure every enabled campaign has ≥2 ad groups × ≥2 ads, ≥2 sitelinks, US geo targeting; no single-word keywords; pause QS 1–2 keywords; add negatives (blood drive, plasma, red cross, for sale, black market, price, jobs); confirm conversion tracking (Google tag AW-599305263) has ≥1 working conversion action (Donate click); confirm the annual Ad Grants program survey is done.

## 2026-11-18 1:02pm ET: replied to Google (case 7-9611000041369, thread 1a1eb797572a012e), Lauren OK'd the text
- Found: account is READ-ONLY. Banner says "deactivated for not complying with Website policy"; Taqdees's email says "Account management policy". Can't edit campaigns until Google restores access.
- Reply: committed to Maximize clicks, remove the 2020 campaigns, ≥2 ad groups × 2 ads + sitelinks, no single-word or QS 1–2 keywords, negatives and CTR >5%, conversion tracking; website meets policy. Asked them to restore edit access.
- NEXT: when Google replies or edit access returns, do all of the above at once, then reply "done".

## 2026-11-19 daily check (read only)
- Gmail: no new reply from Google Ad Grants support on case 7-9611000041369 (last message is our Nov 18 1:02pm reply). No new Google Ads/Ad Grants emails.
- Ads UI (684-224-8625): red banner still "Your account is deactivated for not complying with Google Ad Grants' Website policy". Nov 1–19: 0 clicks, 2 impr, $0.00.
- No changes made. Still waiting on Google.

## 2026-11-19 (Giving Tuesday task) read-only check
- Ads UI banner for 684-224-8625 still: "Your account is deactivated for not complying with Google Ad Grants' Website policy". No new Google email. Giving Tuesday ad group NOT added (on hold until reactivated).

## 2026-11-20 daily check (read only)
- Gmail: no new reply from Google Ad Grants support on case 7-9611000041369 (latest message is still our Nov 18 reply). No new Google Ads/Ad Grants emails.
- Ads UI (684-224-8625): red banner still "Your account is deactivated for not complying with Google Ad Grants' Website policy". Nov 1–20: 0 clicks, 2 impr, $0.00.
- No changes made. Still waiting on Google.

## 2026-11-21 daily check (read only)
- Gmail: no new reply from Google Ad Grants support on case 7-9611000041369 (latest message is still our Nov 18 reply). No new Google Ads/Ad Grants emails.
- Ads UI (684-224-8625): red banner still "Your account is deactivated for not complying with Google Ad Grants' Website policy". Nov 1–21: 0 clicks, 2 impr, $0.00.
- No changes made. Still waiting on Google (3 business days since our reply; consider a polite follow-up on the thread if nothing by Nov 25, with Lauren's OK).

## 2026-11-22 daily check (read only)
- Gmail: no new reply from Google Ad Grants support on case 7-9611000041369 (latest message is still our Nov 18 reply). No new Google Ads/Ad Grants emails.
- Ads UI (684-224-8625): banner still "Your account is deactivated for not complying with Google Ad Grants' Website policy"; "New campaign" greyed out. Nov 1–22: 0 clicks, 2 impr, $0.00.
- No changes made. Still waiting on Google (follow-up on the thread suggested if nothing by Nov 25, with Lauren's OK).

## 2026-11-23 daily check (read only)
- Gmail: on Nov 22 11:59am ET a follow-up was sent on case 7-9611000041369 (thread 1a1eb797572a012e) asking Google to restore edit access or make the changes themselves.
- Nov 23 6:36am ET Google (Taqdees) replied with the SAME canned text as Nov 18: account deactivated for Account management policy; "Once the account is compliant with the policies, please reply back to this email" and they'll restore $329/day. No answer on edit access. Catch-22: they want fixes, the account is read-only.
- Ads UI (684-224-8625): banner still "Your account is deactivated for not complying with Google Ad Grants' Website policy". Nov 1–23: 0 clicks, 2 impr, $0.00.
- No changes made. Told Lauren and drafted a short, specific reply for her OK (asks Google to confirm whether we may edit while deactivated, or to turn editing on / make the changes, and to say which policy applies, since banner says Website and email says Account management). Not sent.

## 2026-11-24 daily check (read only)
- Gmail: no new answer from Ad Grants support. Only new message: Nov 24 6:48am ET no-reply@google.com feedback survey on case 7-9611000041369 ("How'd that go?") — Google may treat the case as closed. Yesterday's drafted reply (asking whether we may edit while deactivated / to turn editing on) has NOT been sent; still waiting on Lauren's OK.
- Ads UI (684-224-8625): banner still "Your account is deactivated for not complying with Google Ad Grants' Website policy"; "New campaign" greyed out. Nov 1–24: 0 clicks, 2 impr, $0.00.
- No changes made.

## 2026-11-24 11:20 AM reply sent (Lauren OK)
- Replied on case 7-9611000041369 (thread 1a1eb797572a012e, msg 1a20e5a0ce3e1482): GA G-8W5DN2825L + Ads tag AW-599305263 now on every page; asked Google to restore edit access or make the fixes; asked which policy applies (Website vs Account management). Backup plan if no help by ~Dec 1: new Ad Grants application via Google for Nonprofits.
- 11:21 AM second email sent (Lauren asked): "we have now written you four times", asked for edit access / changes or escalation (msg 1a20e5bcc0f5fb03).
- 11:22 AM third email sent (Lauren asked): "you keep saying fix the problems while we cannot; please respond to what we are actually asking" + 3 numbered questions (msg 1a20e5d05010035a).

## 2026-11-25 daily check (read only)
- Gmail: Nov 25 9:13am ET Google (Taqdees) replied on case 7-9611000041369 (thread 1a1eb797572a012e, msg 1a2130e44b9e4f2f), first specific ask: "the bid strategy has not yet been updated". Change **Save One Person- Branded** and **Save One Person- Organ Donation** to "Maximize Conversions" or "Maximize Conversion Value", status "Enabled", then notify them.
- Also Nov 24 11:09pm ET: "Ads disapproved (1)" for campaign Save One Person- Blog (Misleading content / unreliable claims).
- Ads UI (684-224-8625): banner still "deactivated for not complying with Google Ad Grants' Website policy"; page says "You have read-only access to this account", so we CANNOT make Google's change. Nov 1-25: 2 impr, $0.
- Current state: Save One Person- Branded = Eligible, Maximize clicks, $15/day. Save One Person- Organ Donation = Paused, Maximize clicks, $30/day, some ads disapproved. Still Eligible: SOP Grant - Living Kidney Donors (Max conv), Help William Find a Kidney Donor, Holiday Gifts That Give Back (must be paused when editable). Old 2020 campaigns + 2 "Algorithm" campaigns now show Removed.
- No changes made. Sent Lauren Google's ask + a draft reply (asks Google to restore edit access or make the bid change themselves). Not sent to Google; waiting for her OK. Note: Google's ask overrides our "keep Maximize clicks" plan for these 2 campaigns; Lauren told.

## 2026-11-26 daily check: account REACTIVATED in Google Ads (Ad Grants not yet restored)
- Gmail: 6:07am ET ads-account-noreply@google.com "Your Google Ads account has been reactivated" (generic; account is editable again).
- 6:11am ET new case 4-0316000041441 (agent Rajani): grant still "deactivated for Website Policy"; "We cannot approve ... saveonepersonnow.org since it does not comply with Ad Grants Website policy." Asks us to tell them once the domain is compliant (or remove ads to that domain), then reply so they restore $329/day.
- 10:10am ET case 7-9611000041369 (Taqdees): same ask again — change **Save One Person- Branded** to Maximize Conversions (or Max Conv. Value), status Enabled, then reply.
- Ads UI: red deactivation banner GONE; "New campaign" active; edit menus work. Billing: "We don't bill you" (no cost risk). Nov 1–26: 2 impr, 0 clicks, $0.
- CHANGE: paused **Holiday Gifts That Give Back** (pointed to gifts/shop pages) — "Your change has been saved".
- Still enabled: Save One Person- Branded (Eligible, Max clicks, $15/day), Help William Find a Kidney Donor (Max clicks, $120/day), SOP Grant - Living Kidney Donors (Max conv, $329/day).
- NOT done, waiting on Lauren: switching Branded to Maximize Conversions (Google's ask; on the "tell Lauren first" list); replies to both Google cases (draft sent to Lauren). Bigger work (Donate campaign, CTR, sitelinks) on hold until Google confirms grant restored.

## 2026-11-26 6:14 PM ET: Branded bid strategy changed (Lauren OK in chat)
- Found Save One Person- Branded still on Maximize clicks although the 1:33 PM reply to Taqdees said it was switched. With Lauren's explicit OK, changed Bidding to Maximize conversions and saved. Campaign now "Eligible (Learning)", $15/day.
- Organ Donation ($30/day) still Paused, Max clicks, some ads disapproved. Help William ($120/day) Max clicks. Living Kidney Donors ($329/day) Max conversions.
- Shop cleanup today (removed $19,995 program, $499 membership, 3 free referral items) not yet reported to Rajani (case 4-0316000041441); draft pending Lauren's OK.

## 2026-11-26 10:30 PM ET: follow-up sent to Rajani (Lauren OK)
- Replied on case 4-0316000041441 (thread 1a21459e9e899206, msg 1a21b0d2d3edac7a): shop cleanup (removed $19,995 program, $499 membership, 3 free referral items), proceeds statement, dedicated donate page, Branded now Maximize conversions. Asked for re-review. Expect reply within ~5 business days.

## 2026-11-27 daily check: AD GRANTS RESTORED
- Gmail: Nov 27 7:45am ET googlegrants-support@google.com on case 7-9611000041369 (thread 1a1eb797572a012e, msg 1a21d0a2f7e3eaa1): "fully compliant", deactivation lifted, spending limit back to $10,000/month. No new message on case 4-0316000041441.
- Ads UI (684-224-8625): no deactivation banner; editable. Nov 1–27: 2 impr, 0 clicks, $0.
- Change history shows manual edits TODAY by save1person1@gmail.com (not by this routine): 9:03 AM ET Save One Person- Branded PAUSED; 9:04 AM ET Help William campaign changed (now Maximize conversions); 9:19–9:20 AM ET Branded ads edited and several old ads removed. Asked Lauren to confirm these were hers.
- Campaign state now: Enabled = SOP Grant - Living Kidney Donors ($329/day, Max conv, Eligible (Limited)) and Help William Find a Kidney Donor ($120/day, Max conv, Eligible (Limited)). Paused: Branded ($15), Organ Donation ($30, some ads disapproved), Holiday Gifts That Give Back ($100), P-Max and old Target CPA campaigns. Enabled daily budgets add up to $449 (LKD $329 + HW $120). Google caps grant spend at $329/day so no cost risk; did not raise anything.
- Problem: every campaign shows "Conversion tracking setup is incomplete". Ad Grants requires valid conversion tracking, and Max-conversions campaigns with no working conversions tend to get almost no impressions (explains 0 traffic).
- No changes made by this routine today (someone was editing the account this morning; avoided overlapping edits). Next run: confirm with Lauren, then fix conversion tracking, enforce 2 ad groups/2 ads/2 sitelinks + CTR rules, and build "Donate to Save a Life" -> /donate.
- CHIEF_OF_STAFF.md status line updated to "reactivated".

## 2026-11-27 (later): who made this morning's edits
- Lauren's side confirmed: the 9:03–9:20 AM ET Ads edits (made with Lauren's OK; Branded ads pointed to old saveoneperson.org and said "8 lives") (Branded PAUSED, Help William switched to Maximize conversions, Branded ads edited, old ads removed) were made by ANOTHER Claude program/session, not by Lauren by hand. Nothing changed by the weekly-report run.
- Not yet decided: whether to keep those edits (especially Branded staying paused). Next Ads run: check with Lauren before reversing anything, and make sure only one Claude session edits the Ads account at a time.

## 2026-11-27 ~7 PM ET: Lauren's instruction — keep Maximize conversions
- Lauren: "don't undo it ... don't get us kicked off." Do NOT switch any campaign to Maximize clicks. Google (Taqdees, case 7-9611000041369) required Maximize conversions to restore the grant; Rajani's "begin with Maximize clicks" line (case 4-0316000041441) is boilerplate, not a request.
- Rajani's Nov 27 1:27 PM email (case 4-0316000041441) still says saveonepersonnow.org not approved / remove ads to it. Reply DRAFTED in Gmail (draft r-6380932194766076519, thread 1a21459e9e899206): new site replaces approved saveoneperson.org (Lauren confirmed it forwards to saveonepersonnow.org), cites case 7-... "fully compliant", asks Google to approve the domain and confirm no ads need removing. Not sent; waiting on Lauren.
- Next fix (needs Lauren's YES): finish conversion tracking (sign-ups/donations counted) so Maximize conversions campaigns get shown.

## 2026-11-28 8:20 AM ET: conversion tracking check (Lauren asked)
- Site code already sends the "Website form submitted (all sign-up forms)" conversion (AW-599305263/a4R7CJGSybkdEK_Y4p0C) after a successful submit on Newsletter, Become a Donor, Submit a Request, Media Alerts and Contact forms (src/lib/adsConversion.ts). Label matches the Ads event snippet exactly, and it is in the live JS bundle.
- Ads status "Misconfigured / Conversion has never received data" = no form submission has fired it yet, not a setup error. GA4 "Form Interaction - All Forms" = Awaiting conversions.
- Sent ONE test conversion ping from the live site (event_label "tag-test", no form data, no ad click so it is not credited to any campaign). Google received it (googleadservices.com/pagead/conversion/599305263 request). Status should clear within ~3-24 h.
- No website code changed. No Ads settings changed.
- Real gap: donations go through Shopify (save-one-person.myshopify.com), not tracked in Ads yet.

## 2026-11-28 daily check (scheduled run)
- Gmail: no new Google Ads / Ad Grants emails since the Nov 27 messages already logged. Rajani's case 4-0316000041441 still open; reply draft still waiting on Lauren.
- Ads UI (684-224-8625): no deactivation banner; notification "Your account is unsuspended". Nov 1–28: 2 impr, 0 clicks, $0. Enabled budgets still total $449/day (same as yesterday).
- No changes made (per Lauren's Nov 27 instructions: keep Maximize conversions; confirm with her before further edits; one Claude session editing at a time).

## 2026-11-29 daily check (scheduled run)
- Gmail (last 2 days): no new Google Ads / Ad Grants emails. Latest Google message is still Rajani's Nov 27 1:27 PM ET (case 4-0316000041441), already logged. Our reply on that case went out Nov 27 ~6:58 PM ET (msg 1a21f72466b8edcf); no answer from Google yet.
- Ads UI (684-224-8625): no deactivation banner; "no outstanding account issue". Only a generic "Improve account security" prompt (not acted on). Nov 1–29: 2 impr, 0 clicks, $0 — still no traffic since reactivation.
- No changes made (only the "morning and night checkup" task edits Ads; Lauren's Nov 27 rules stand).

## 2026-12-01 weekly growth task: NO Ads changes (proposal only)
- Per CHIEF_OF_STAFF "Claude is the Google Ads expert" rule (Nov 27): only the "morning and night checkup" task edits Ads, and only after Lauren's plain YES. This run did not open or change the Ads account.
- PROPOSED ad group for the checkup task (needs Lauren's YES), campaign "SOP Grant - Living Kidney Donors" in Save One Person Inc. (684-224-8625):
  - Name: "Not a Match - Paired Exchange". Final URL: https://www.saveonepersonnow.org/blog/not-a-match-you-can-still-help-paired-kidney-exchange (mission page, live Dec 1).
  - Phrase-match keywords (none repeat the Myth vs Fact group): "kidney paired donation", "kidney donor chain", "not a kidney match", "incompatible kidney donor", "how does a kidney swap work", "kidney exchange program", "what if i am not a kidney match", "paired donation kidney transplant", "kidney swap chain", "living donor paired exchange".
  - RSA 1 headlines: Not a Kidney Match? | You Can Still Help | How a Kidney Swap Works | Paired Kidney Exchange | One Gift, Several Lives | Help a Loved One Get a Kidney | Questions to Ask Your Center | Save One Person. Descriptions: "Tested to donate a kidney but not a match? A kidney swap may still help your loved one." / "Plain-language guide to paired kidney exchange and donor chains. Free to read."
  - RSA 2 headlines: Kidney Swap Explained | Not a Match Is Not the End | Living Donor Paired Exchange | How Donor Chains Work | Free Living Donor Guide | Real Stories, Real Lives | Talk to a Transplant Center | Save One Person. Descriptions: "When Bonnie saw a Save One Alert on PIX11, she joined a kidney swap. Learn how it works." / "Willing to donate but not a match? Learn your options, then ask a transplant center."
  - Also still pending from Nov 24: "How Living Donation Works" group -> /blog/how-living-kidney-donation-works.

## 2026-12-01 ~2:15 PM ET: Ad Grant deactivated (Rajani Nov 30) -> site fixes + re-review request
- Found Rajani's Nov 30 2:51 PM ET email (case 4-0316000041441): account 684-224-8625 DEACTIVATED for Website Policy; saveonepersonnow.org not approved; options: make domain compliant and reply, or remove all ads to it. (Missed in earlier checks; told Lauren.)
- Lauren "FIX GOOGLE": live site changes (commits 637d45a, dcc8b84, 10d6637): About first in top menu; all quick-donate amount buttons -> /donate?amount=N (dedicated donation page, preselects amount); footer location "Save One Person · Sunny Isles Beach, FL 33160" (no street, Lauren's privacy choice) + EIN; lighter hero image (webp 800/1600) for mobile LCP (PageSpeed mobile before: Perf 61, LCP 8.7s, A11y 96, BP 100, SEO 100).
- Checked: shop has no wellness/off-mission items (moved to goblessyourself.org; /go-bless-yourself redirects); all 136 sitemap pages + 24 other internal links return 200; About has mission + board; HTTPS, no mixed content.
- SENT reply to Rajani (Lauren "send to rajani"), msg 1a23306357a16234, asking re-review/approval of saveonepersonnow.org. Ads UI not checked (Chrome + built-in browser signed out of Google Ads). No Ads changes made.
- Payments: /donate -> Shopify (save-one-person.myshopify.com, $25 steps) or Kit any-amount (Kit Stripe Express set up by Lauren Nov 26 with Save One Person bank; $0 balance, no payouts yet).

## 2026-12-02 ~10:20 AM ET: Ad Grants follow-up check (scheduled)
- Gmail: no reply from Google since our Dec 1 re-review request to Rajani (case 4-0316000041441, msg 1a23306357a16234). Latest Google message is still Rajani's Nov 30 "deactivated for Website Policy". Case 7-9611000041369: nothing new.
- The Nov 25 "one-time approval" request has been overtaken by the Website Policy deactivation; that is the open issue now.
- No Ads changes. Next: re-check Dec 3 afternoon; if still nothing, draft a short polite follow-up in the same thread and show Lauren before sending.

## 2026-12-02 daily check (scheduled run)
- Gmail (last 3 days): no reply from Google yet. Latest on case 4-0316000041441 is still our Dec 1 re-review request (msg 1a23306357a16234). Rajani's Nov 30 deactivation (Website Policy) stands until Google answers.
- Ads UI (684-224-8625): no deactivation banner shown in the UI (only old "Your account is unsuspended" notice from Nov 27 + generic "Improve account security" prompt, not acted on). Nov 25–Dec 1: 0 impr, 0 clicks, $0. The grant deactivation is a program status from Google's email, so NOT treated as reactivated.
- No changes made. CHIEF_OF_STAFF.md status not changed.

## 2026-12-03 ~12:10 PM ET: OFFICIAL reactivation form submitted (Lauren: "why you waiting", "finish google grants first")
- Lesson: emailing Rajani's case thread does NOT trigger a re-review. Google's policy page: after a rejection, fix the site and resubmit via the official form. The "additional domain" form (support.google.com/nonprofits/contact/grants_v) says deactivated accounts must use the REACTIVATION form instead.
- Submitted "Request to reactivate Ad Grants account" (support.google.com/grants/contact/Request_for_reactivation_cases_2): Lauren Finkelstein, 684-224-8625, save1person1@gmail.com; message asks to approve saveonepersonnow.org as our domain (replaces approved saveoneperson.org, which forwards to it) and reactivate; one-time approval box checked (Lauren gave this approval Nov 25). Confirmation: "Your email has been sent". Reply comes by email.
- Google for Nonprofits: org "Save One Person" Verified; Ad Grants status "Approved", Customer ID 684-224-8625. No website field to edit in the profile.
- Ads UI: enabled = SOP Grant - Living Kidney Donors ($329/day, Max conv, Eligible) + Help William Find a Kidney Donor ($120/day, Max conv, Eligible). 0 impr Nov 26-Dec 2. Conversions page: no data yet (expected while ads aren't serving).
- Also sent Rajani a follow-up at 11:57 AM in case 4-0316000041441.

## 2026-12-03 2:30 PM ET: scheduled reply check
- Gmail: no Google reply yet. Follow-up and the official reactivation form were already sent today (11:57 AM / ~12:10 PM, see above), so no new draft. No Ads changes.

## 2026-12-04 6:50 AM — site changes for the Ad Grants review (Lauren OK)
- Removed expired HolidayBanner ("raising $5,000") and GivingTuesdayBanner.
- Moved "Gifts That Give" out of the header menu; footer link renamed from "Shop" to "Gifts That Give". Put it back in the top menu after Google approves saveonepersonnow.org.

## 2026-12-04 daily check (scheduled run)
- Gmail (last 2 days): Google auto-reply Dec 3 12:06 PM ET to our reactivation form, new case 7-7240000041746: "processing your request... expect an email from one of our support agents within the next 5 business days" (so by ~Dec 10). Not a request for info. No new reply on case 4-0316000041441.
- Ads UI (684-224-8625): no deactivation banner (only generic "Improve account security" prompt, not acted on). Nov 27-Dec 3: 0 clicks, 0 impr, $0. Grant still treated as deactivated (Rajani Nov 30) until Google says otherwise.
- No changes made. CHIEF_OF_STAFF.md status not changed.

## 2026-12-05 daily check (scheduled run)
- Gmail (last 3 days): nothing new since Dec 3. Noted for the record: Rajani's Dec 3 12:08 PM ET reply on case 4-0316000041441 (after our 11:57 follow-up) was the same "deactivated for Website Policy / cannot approve saveonepersonnow.org" template as Nov 30, with no new specifics. Official reactivation case 7-7240000041746 (Dec 3 auto-reply): agent reply expected within 5 business days (~Dec 10).
- Ads UI (684-224-8625): no deactivation banner (only generic "Improve account security" prompt, not acted on). Nov 28-Dec 4: 0 clicks, 0 impr, $0. Still treated as deactivated.
- No changes made. CHIEF_OF_STAFF.md status not changed.

## 2026-12-06 daily check (scheduled run)
- Gmail (last 3 days): nothing new from Google. Reactivation case 7-7240000041746: only the Dec 3 auto-reply (agent reply expected by ~Dec 10). Case 4-0316000041441: no new reply.
- Ads UI (684-224-8625): no deactivation banner (only generic "Improve account security" prompt, not acted on). Nov 29-Dec 5: 0 clicks, 0 impr, $0. Still treated as deactivated.
- No changes made. CHIEF_OF_STAFF.md status not changed.

## 2026-12-07 daily check (scheduled run)
- Gmail (last 2-3 days): nothing new from Google. Reactivation case 7-7240000041746: still only the Dec 3 auto-reply (agent reply expected by ~Dec 10). Case 4-0316000041441: no new reply.
- Ads UI (684-224-8625): no deactivation banner (only generic "Improve account security" prompt, not acted on). Nov 7-Dec 6: 0 clicks, 2 impr, $0. Still treated as deactivated.
- No changes made. CHIEF_OF_STAFF.md status not changed.

## 2026-12-08 daily check (scheduled run)
- Gmail (last 2-3 days): nothing new from Google. Our follow-up to Rajani went out today 8:46 AM ET (msg 1a255e7f5c9f778a, case 4-0316000041441: paid course/workbook/kit removed; mentions additional-domain case 7-7240000041746). Last Google reply is still Rajani's Dec 3 template. Reactivation case 7-7240000041746: only the Dec 3 auto-reply (agent reply expected by ~Dec 10).
- Ads UI (684-224-8625): no deactivation banner (only generic "Improve account security" prompt, not acted on). Nov 8-Dec 7: 0 clicks, 2 impr, $0. Still treated as deactivated.
- No changes made. CHIEF_OF_STAFF.md status not changed.

## 2026-12-08 weekly growth task: NO changes (ready-to-build ad groups for the Ads checkup task)
- Not touched: account still treated as deactivated (Dec 8 daily check above) and only the "morning and night checkup" task edits Ads after Lauren's YES (CHIEF_OF_STAFF rule, Nov 27). Build these once Google reactivates, in "SOP Grant - Living Kidney Donors":
- Ad group "Living Donor Success Stories" -> https://www.saveonepersonnow.org/blog/strangers-who-said-yes-living-kidney-donors-found-through-the-media
  - Phrase keywords (10): "living kidney donor stories", "kidney donor success stories", "donated kidney to a stranger", "giving a kidney to a stranger", "stranger donated a kidney", "living donor success story", "how to find a kidney donor", "kidney donor found through tv", "altruistic kidney donor", "kidney swap success story"
  - RSA 1 headlines: Strangers Who Gave a Kidney | Real Living Donor Stories | One Story Found a Donor | 6 True Kidney Donor Stories | Heard It on the Radio | Saw It on PIX11 | Could You Be the Next Donor? | Free Living Donor Guide | Nonprofit Save One Person | Read Their Stories. Descriptions: "Real people saw one story on TV or radio and became living kidney donors. Read how." / "Starting screening never commits you. Learn how living kidney donation works."
  - RSA 2 headlines: Donate a Kidney to a Stranger | How Donors Were Found | Living Kidney Donation | Stories That Saved Lives | One Alert, Eight Lives | Join the Donor List | No Cost to Sign Up | Save One Person | Help a Child Get a Kidney | Share a Story Today. Descriptions: "From Brooklyn to London to Israel: one Save One Alert led to a kidney transplant." / "Join our living donor list or share a story. A transplant center makes every medical decision."
- Ad group "Donante de Riñón (Español)" -> https://www.saveonepersonnow.org/es/hazte-donante (Spanish ads; add Spanish to campaign languages first)
  - Phrase keywords (8): "donante de riñón", "donar un riñón en vida", "cómo donar un riñón", "donante de riñón en vida", "trasplante de riñón donante vivo", "ser donante de riñón", "donar riñón a un niño", "necesito un donante de riñón"
  - RSA headlines: Hazte Donante de Riñón | Donar un Riñón en Vida | Inscribirte No Te Obliga | Salva una Vida | Organización Sin Fines de Lucro | Un Niño Necesita un Riñón | Así Funciona la Donación. Descriptions: "Únete a nuestra lista de donantes en vida. Te avisamos cuando alguien te necesite." / "El centro de trasplantes hace todas las pruebas. Puedes detenerte en cualquier momento."
- No budget, billing, terms or settings touched.

## 2026-12-09 daily check (scheduled run)
- Gmail (last 3 days): nothing new from Google. Last item is our Dec 8 8:46 AM ET follow-up on case 4-0316000041441. Reactivation case 7-7240000041746: still only the Dec 3 auto-reply (agent reply expected by ~Dec 10).
- Ads UI (684-224-8625): no deactivation banner (only generic "Improve account security" prompt, not acted on). Nov 9-Dec 8: 0 clicks, 2 impr, $0. Still treated as deactivated.
- No changes made. CHIEF_OF_STAFF.md status not changed.

## 2026-12-10 daily check (scheduled run)
- Gmail (last 2 days): NEW Google reply Dec 9 11:30 AM ET from Rajani on case 4-0316000041441. Still "deactivated for Website Policy; cannot approve saveonepersonnow.org". Offers two paths: (1) pause/delete all ads pointing to saveonepersonnow.org and use only the approved domain, or (2) bring saveonepersonnow.org into compliance or request review of a different domain; then reply to that email and they will reactivate at $329/day. No specific pages named.
- Our reply already went out Dec 10 1:38 AM ET (msg in thread 1a21459e9e899206, sent by another session): lists all site fixes and asks exactly which pages/policy parts fail, whether the domain change is the blocker, and offers a call/escalation. No new Google answer yet. Reactivation case 7-7240000041746: still only the Dec 3 auto-reply (agent reply was expected by ~Dec 10).
- Note on option (1): saveoneperson.org forwards to saveonepersonnow.org, so pointing ads at it likely still lands on the unapproved domain. Not acted on.
- Ads UI (684-224-8625): no deactivation banner (only generic "Improve account security" prompt, not acted on). Nov 10-Dec 9: 0 clicks, 2 impr, $0. Still treated as deactivated.
- No changes made. CHIEF_OF_STAFF.md status not changed.

## 2026-12-11 daily check (scheduled run, ~10 AM ET)
- Gmail (last 2 days): Rajani (Dec 10 11:07 AM ET, case 4-0316000041441) and Surya (Dec 11 4:54 AM ET, NEW case 0-5793000041769) both sent the same answer: still deactivated for Website Policy; saveonepersonnow.org not approved; remove/pause all ads to saveonepersonnow.org (use only the approved domain) or fix/submit a domain, then reply and they restore $329/day.
- Google Ads email Dec 11 12:13 AM ET "Ads disapproved (32)": "One website per ad group" (20 ads in Help William, 12 in SOP Grant - Living Kidney Donors; ads in one ad group had mixed domains, likely mid-switch) + 1 asset "Inappropriate content".
- Another session already replied to BOTH threads Dec 11 9:46 AM ET saying all ads/sitelinks now use only saveoneperson.org and saveoneperson.org names itself the official address (site commit 4f51dc0); asked to reactivate. No Google answer yet.
- Ads UI (684-224-8625): no deactivation banner (only generic "Improve account security" prompt, not acted on). Nov 11-Dec 10: 0 clicks, 0 impr, $0. Ads list (Enabled+Paused filter) shows no ads. Still treated as deactivated.
- No changes made by this run. CHIEF_OF_STAFF.md status not changed.

## 2026-12-12 daily check (scheduled run, ~3 PM ET)
- Gmail (last 2 days): nothing new from Google. Last items are our Dec 11 9:46 AM ET replies on cases 4-0316000041441 and 0-5793000041769, plus the Dec 11 "Ads disapproved (32)" email (already logged). No Google answer yet.
- Ads UI (684-224-8625): no deactivation banner (only generic "Improve account security" prompt, not acted on). Nov 12-Dec 11: 0 clicks, 0 impr, $0. Notifications bell shows an undated "Your account is unsuspended" item, most likely the old Nov 27 one; with no Google email and Google support still saying deactivated on Dec 11, NOT treated as reactivated.
- No changes made. CHIEF_OF_STAFF.md status not changed.

## 2026-12-13 daily check (scheduled run, ~4 PM ET)
- Gmail (last 2 days): nothing new from Google Ads / Ad Grants support (only a Google Alert). Last items are still our Dec 11 9:46 AM ET replies on cases 4-0316000041441 and 0-5793000041769. No Google answer yet.
- Ads UI (684-224-8625): no deactivation banner (only generic "Improve account security" prompt, not acted on). Nov 13-Dec 12: 0 clicks, 0 impr, $0. Still treated as deactivated.
- No changes made. CHIEF_OF_STAFF.md status not changed.

## 2026-12-14 daily check (scheduled run, ~10:20 AM ET)
- Gmail (last 2 days): nothing new from Google Ads / Ad Grants support. Last items are still our Dec 11 9:46 AM ET replies on cases 4-0316000041441 and 0-5793000041769. No Google answer yet.
- Ads UI (684-224-8625): no deactivation banner (only generic "Improve account security" prompt, not acted on). Nov 14-Dec 13: 0 clicks, 0 impr, $0. Still treated as deactivated.
- No changes made. CHIEF_OF_STAFF.md status not changed.

## 2026-12-15 daily check (scheduled run, ~10:20 AM ET)
- Gmail: nothing new from Google Ads / Ad Grants support. Last items are our own follow-ups sent Dec 14 ~1:45 PM ET (by another session) on cases 0-5793000041769 (Surya) and 4-0316000041441 (Rajani), asking for reactivation. No Google answer since Dec 11.
- Ads UI (684-224-8625): no deactivation banner (only generic "Improve account security" prompt, not acted on). Nov 15-Dec 14: 0 clicks, 0 impr, $0. Bell still shows the undated "Your account is unsuspended" item (already seen Dec 12). Overview shows "SOP Grant - Living Kidney Donors" as Eligible (Misconfigured): "Your website is missing a Google tag"; "Help William" Eligible. Still treated as deactivated (Google's last word, Dec 11).
- To check once reactivated: the missing Google tag notice (may relate to the Dec 11 switch to saveoneperson.org; not confirmed).
- No changes made. CHIEF_OF_STAFF.md status not changed.

## 2026-12-15 weekly growth task: NO changes (ready-to-build ad group for the Ads checkup task)
- Not touched: account still treated as deactivated (Dec 15 daily check above) and only the checkup task edits Ads after Lauren's YES. Build once Google reactivates, in "SOP Grant - Living Kidney Donors". Use the **saveoneperson.org** address (the approved domain), one domain per ad group.
- Ad group "News Stories That Find Donors" -> https://saveoneperson.org/blog/lauren-finkelstein-tv-producer-who-uses-the-news-to-find-living-kidney-donors
  - Phrase keywords (10, avoiding the blocked "kidney donor" wording): "living donor stories", "how to find a living donor", "living donor needed", "help someone find a living donor", "living donor found on the news", "stranger gives a kidney", "give a kidney to a stranger", "kidney transplant stories", "news stories that save lives", "save one person"
  - RSA 1 headlines: One News Story Found a Donor | She Saw Him on the News | TV Stories That Save Lives | Meet Lauren Finkelstein | Could You Be a Living Donor? | As Seen on PIX11 and FOX 5 | Share a Story, Save a Life | Nonprofit Save One Person | Five Minutes Can Save a Life | Read How It Started. Descriptions: "A TV producer asked: what if the news helped save one person? Read what happened next." / "Real people saw one story on TV or radio and became living donors. See how you can help."
  - RSA 2 headlines: How Strangers Become Donors | A TV Producer's Life Mission | Help Someone Find a Donor | Real Living Donor Stories | Media That Saves Lives | Get Our Media Alerts | Heard on 1010 WINS | Join the Save One Alert | A Nonprofit Using the News | Share One Story Today. Descriptions: "Save One Person shares the stories of people who need a living donor. Read, share or join." / "Work in TV, radio or podcasts? Get stories of real people who need a living donor now."
- No budget, billing, terms or settings touched.

## 2026-12-16 daily check (scheduled run, ~10:20 AM ET): REACTIVATED
- Gmail: Rajani, Dec 15 12:13 PM ET, case 4-0316000041441: account 684-224-8625 "now fully compliant", deactivation lifted, limit back to $10,000/month. No request from Google.
- Ads UI (read-only, built-in browser; Chrome extension not connected): Policy page says no account issues. Only banner is the generic "Improve account security" prompt (not acted on).
- The 4 campaigns from the Dec 15 rebuild (see outreach-log.md) are now ENABLED and "Eligible (Learning)": Become a Living Kidney Donor $120, Children Need a Living Kidney Donor $100, Year-End Giving $80, Save One Person Brand $29 = $329/day. Change history shows at least three switched on Dec 15, 3:42-3:46 PM account time (Mountain), by save1person1@gmail.com. Enabling was not logged; Lauren's OK for that step was not found in ops/. Old campaigns "SOP Grant" and "Help William" are paused.
- Bidding is Maximize conversions on all 4. Dec 1-16: 1 impression, 0 clicks, 0 conversions, $0.
- Sitelinks (account level, 4): 3 Eligible (Success Stories, Give a Year-End Gift, Become a Living Donor), 1 DISAPPROVED: "Children Need Donors" / "Meet kids who need a living kidney" / "donor. See how to get tested." (Inappropriate content; Google email Dec 15 7:21 PM ET). Three working sitelinks still meet the 2-sitelink minimum.
- Suggested fix, needs Lauren's YES: "Meet the Children" / "Read their stories." / "See how you can help." -> https://www.saveoneperson.org/urgent-requests
- Policy page also lists 10 ad issues; the 5 visible ones are all old ads in "Save One Person- Blog (Target CPA)". The rest were not opened.
- Not checked: keyword-level status (22 keywords held by the organ policy on Dec 15), Quality Scores.
- NOTE: the "morning and night checkup" task prompt still says ads must never use saveoneperson.org. That is out of date; the approved domain is saveoneperson.org. Do not "fix" the ads back.
- No changes made in Google Ads. CHIEF_OF_STAFF.md status updated.

## 2026-12-17 daily check (scheduled run, ~10:30 AM ET, look only)
- Gmail (last 4 days): no new message from Google Ads / Ad Grants support since Dec 15 (reactivation, plus the 1 disapproved sitelink email). No request from Google.
- Ads UI (684-224-8625, Chrome): still ACTIVE, no deactivation banner (only the generic "Improve account security" prompt, not acted on).
- Ads are showing: Nov 17-Dec 16 = 6 impressions (5 of them Dec 16), 1 click, CTR 16.67%, 0 conversions, $6.80. By campaign: Brand 2 impr / 1 click; Become a Living Kidney Donor 4 / 0; others 0.
- **NEW, not found logged in ops/: a 5th live campaign, "Urgent Requests - Patients", $100/day**, bulk uploaded today ~6:36-6:38 AM account time (8:36-8:38 AM ET) by save1person1@gmail.com. Account budget total is now **$429/day**, above the $329/day limit in the task rules. No record of Lauren's OK found in ops/. Suggested fix, needs Lauren's YES: Children Need a Living Kidney Donor $100 -> $50 and Urgent Requests - Patients $100 -> $50 and Become a Living Kidney Donor stays $120, Year-End $80, Brand $29 = $329/day.
- Also not logged here: Dec 16 bulk uploads of 31 phrase keywords (9:59 AM account time) and the "James Ellsworth" ad group in Become a Living Kidney Donor (11:36 AM account time).
- Change history shows one ad created for James Ellsworth, Cleto Rodriguez and DJ Pavasaris (list only partly read); to check: 2 ads per ad group.
- "Save One Person Brand" shows Eligible (Misconfigured): "Your website is missing a Google tag". The Google tag script does load on www.saveoneperson.org (checked in Chrome today), so this may be Google not having detected it yet. Not confirmed; recheck.
- Still open from Dec 16: disapproved "Children Need Donors" sitelink, fix needs Lauren's YES. Not checked: keyword status, Quality Scores, ad-level disapprovals.
- "Holiday Gifts That Give Back" is Paused.
- No changes made in Google Ads (only the morning/night checkup task edits, after Lauren's YES).

## Dec 17, 2026 (12:15 PM ET): health pages + new campaign
- Live: /health/how-to-reduce-stress, /health/heart-healthy-foods, /health/how-much-water-should-i-drink-a-day (saveoneperson.org). Each has Lauren's Health Hack videos, tips, Save One Person Alert (Person of the Week), Save One Alert signup, org donate. Lauren approved.
- New campaign "Health Tips - Save One Person": $100/day, Maximize conversions, Google search, en, United States. Ad groups: Reduce Stress, Heart Healthy Foods, Daily Water. Phrase + exact keywords, 1 RSA each. Upload: 53 rows, no errors.
- Watch CTR morning/night; pause keywords under 4%. Never use "[name] kidney donor" keywords.
- Dec 17, 12:37 PM: added ad group "Peptides" to Health Tips campaign -> /health/are-peptides-safe (Peptide Buzzkill video). 7 phrase + 7 exact keywords and 1 RSA went in; 1 keyword (both match types) rejected for policy.

- 2026-12-17 7:30 PM ET: Peptides RSA disapproved (Unapproved substances; destination contained "BPC-157"). Removed the product name from /health/are-peptides-safe (commit 4a4f427), then appealed ("Made changes to comply"). Appeal accepted for review. Never name specific peptide/supplement products on Ad Grant landing pages.

## 2026-12-18 daily check (scheduled run, ~10:25 AM ET, look only)
- Gmail (last 3 days): nothing new from Ad Grants support since the Dec 15 reactivation. One automatic email Dec 17 2:31 PM ET: Peptides ad disapproved (already fixed and appealed Dec 17).
- Ads UI (684-224-8625, Chrome): still ACTIVE, no deactivation banner (only the generic "Improve account security" prompt, not acted on).
- RESOLVED: Peptides ad now shows Eligible. The disapproved "Children Need Donors" sitelink is no longer in the list; the 3 remaining sitelinks are Eligible.
- Dec 1-18: ~243 impressions, 8 clicks, **account CTR 3.43% (below the 5% rule)**, 0 conversions, $36.77 of grant credit. Nearly all from Health Tips: 235 impr / 7 clicks / 2.98% (Heart Healthy Foods 4.21%, Daily Water 2.14%, Reduce Stress and Peptides 0 impr). Only about a day of data.
- Become a Living Kidney Donor 5 impr / 0 clicks; Brand 2 / 1; Children, Urgent Requests and Year-End 0 impr.
- Daily Water keyword [how much water should you drink a day] is "Rarely shown (low Quality Score)", 17 impr / 0 clicks.
- **Budgets now total $529/day** ($329 limit in the task rules; was $429 on Dec 17, Health Tips added $100). No OK for going above $329 found in ops/ (Lauren's approval is logged for the health pages).
- Health Tips ad groups have 1 ad each (our rule: 2).
- Brand campaign still "Misconfigured: Your website is missing a Google tag"; not rechecked on the site today.
- Suggested, needs Lauren's YES: (1) pause Daily Water; (2) budgets: Become $70, Children $50, Urgent $50, Year-End $80, Brand $29, Health Tips $50 = $329/day.
- Judgment call to watch: general health topics (water, heart foods, peptides) are further from the mission; Ad Grants wants mission-based ads and the account was deactivated for Website policy until Dec 15.
- Not checked: numeric Quality Scores, every ad and keyword status.
- No changes made in Google Ads (only the morning/night checkup task edits, after Lauren's YES).

## 2026-12-19 daily check (scheduled run, ~10:30 AM ET, look only)
- Gmail (last 7 days): nothing new from Google Ads / Ad Grants support since the Dec 17 Peptides disapproval email (handled). No request from Google.
- Ads UI (684-224-8625, Chrome): still ACTIVE, no deactivation banner. Bell: "account is unsuspended", Customer Match, EU political ads status (none acted on).
- Dec 1-19: 626 impressions, 20 clicks, **CTR 3.19% (was 3.43% yesterday; rule is 5%)**, 0 conversions, $101.78 of grant credit. Heart Healthy Foods 284 / 10 (3.52%), Daily Water 331 / 9 (2.72%), Brand 2 / 1. Health Tips is nearly all of the traffic.
- Budgets still total **$529/day** (limit in the task rules: $329). Change history: no newer entry than the Dec 17 Peptides upload.
- Brand still "Misconfigured: Your website is missing a Google tag"; Become a Living Kidney Donor is "Limited by search volume".
- Waiting on Lauren's YES (also asked in the Dec 18 weekly report; no answer found in ops/ or the Gmail search): pause Daily Water; budgets Become $70, Children $50, Urgent $50, Year-End $80, Brand $29, Health Tips $50 = $329/day.
- Not checked: keyword statuses, Quality Scores, every ad's status, Policy manager page (link gave a 404).
- No changes made in Google Ads (only the morning/night checkup task edits, after Lauren's YES).

## 2026-12-20 ~4:20 AM ET (Lauren asked about the "$529 over $329" alert)
- Lowered: Children Need a Living Kidney Donor $100 -> $50, Urgent Requests - Patients $100 -> $50. Account total now $429/day.
- Third change (Become a Living Kidney Donor $120 -> $70) was blocked by the safety check (needs Lauren's explicit OK). Still to do with her YES: Become $70, Health Tips $50 (= $329/day); pause Daily Water ad group (CTR 2.72%).
- Note: Google never charges/spends past the $329/day grant cap; the over-budget setting is a tidy-up, not a money risk.
- 2026-12-20 ~4:25 AM ET, Lauren YES ("You're not following the grant rules... we could lose our account"): Become $120 -> $70, Health Tips $100 -> $50. TOTAL NOW $329/day (Children 50, Urgent 50, Become 70, Year-End 80, Brand 29, Health Tips 50). Paused ad group "Daily Water" (463 impr / 9 clicks MTD).
- Morning/night checkup task (trig_01B5URwTcKKrJe7EdzgtcMef) updated: now emails save1person@aol.com + phone push every run (she wasn't seeing chat-only reports), checks budget total <= $329 and auto-fixes it, uses saveoneperson.org as the approved domain.

## Dec 20, 2026 ~4:56 AM ET — new ads LIVE (bulk upload living-donor-ads-1220.csv)
- Lauren said "Yes, put them live." Upload: 32 changes, 0 errors, finished successfully.
- New ad groups: Become a Living Donor (9 keywords, 2 RSAs), Patient Stories (4 general keywords; Walker Danek, Gavin Durham, Riyanshi Das RSAs), Donate to Charity (6 keywords, 2 RSAs). Heart Healthy Foods got 3 keywords + 1 new RSA.
- Status right after upload: Walker, Gavin, both Donate, How to Become = Eligible (policy review pending); Riyanshi, Heart Healthy Foods List = Under review.
- Budgets unchanged: $175 + $120 + $25 + $9 = $329/day.
- NEXT: once new ads show Approved, pause old "How to Donate a Kidney"/"Donate a Kidney to a Stranger" ads and the James Ellsworth ad group; add sitelinks, negative keywords, conversion tracking, QS-rule; appeal blocked keywords.

## Dec 20, 2026 ~5:07 AM ET — 4 health/longevity ad groups LIVE (health-longevity-ads-1220.csv, 32 changes, 0 errors)
- Lauren's picks: How to live longer naturally, Foods that help you live longer, How to improve gut health, How to reduce inflammation naturally. In Health Tips campaign (budget unchanged $25/day; total still $329).
- New landing pages: /health/how-to-live-longer-naturally, /health/foods-that-help-you-live-longer, /health/how-to-improve-gut-health, /health/how-to-reduce-inflammation-naturally (all live). Each has 5 keywords and 2 RSAs.
- Fixed: Heart Healthy Foods ad pointed to /health/heart-foods (did not exist) -> redirect to /health/heart-healthy-foods.
- Open: Lauren wants the "apple pie" video with Carolyn (Ann Wigmore) on these pages — not found in repo/YouTube yet; asked her.
- 5:10 AM: Lauren OK'd dropping brand ads -> Save One Person Brand campaign PAUSED, its $9 moved to Health Tips ($25 -> $34). Enabled total: 175 + 120 + 34 = $329.
- Proposed (NOT done, awaiting her yes): Health $150 / Living donors $100 / Donations $79.
- 5:13 AM: Healthy Desserts ad group LIVE (6 keywords, 2 RSAs) -> /health/healthy-desserts (Carolyn's "Staying Alive" crunchy snacks/flax crackers video, where they talk about apple pie, + "Stop Buying Chips").
- 5:15 AM: Lauren said "Yeah, let's try it" to the new split. Budgets now: Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79, Brand PAUSED. Total $329/day.
- Rule going forward (Lauren: "we don't have time to play"): each checkup, pause any ad/ad group with ~100+ impressions and CTR under 4%.
- 5:21 AM: New living donor ads showing Eligible -> PAUSED old ad groups James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger (Lauren asked to take them down).

## 2026-12-20 morning checkup (scheduled run, ~7:45 AM ET)
- **No changes made in Google Ads.** Nothing met a pause or budget rule.
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79). Only these 3 campaigns are enabled. OK.
- Dec 1-20: 889 impressions, 27 clicks, **account CTR 3.04% (rule is 5%)**, 0 conversions, $177.51 of grant credit.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 396 / 17 / 4.29%; Daily Water (paused) 463 / 9 / 1.94%; How to Donate a Kidney (paused) 8 / 0; Gut Health 5 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Reduce Stress 4 / 0; Healthy Desserts 4 / 0; Live Longer Naturally 2 / 0; Reduce Inflammation 1 / 0; all others 0. Counts moved by a few while reading.
- Fast rule (100+ impr, under 4%): Daily Water is the only one, already paused. Heart Healthy Foods is just above the line; watch it.
- Disapproved: 1 ad, "Heart Healthy Foods List" (Destination not working, 404 on /health/heart-foods). Google last checked at 5:01 AM ET. The address now redirects to /health/heart-healthy-foods and loads (checked in Chrome). Appeal form was opened and CANCELLED, not submitted: it needs a personal confirmation statement. Needs Lauren's OK.
- Limited: "How to Become a Living Donor" ad (Become a Living Donor), Policy (Clickbait). Still able to run.
- 2-ads rule gaps: Reduce Stress has 1 ad, Peptides has 1 ad, Heart Healthy Foods has 2 but only 1 can run.
- Sitelinks: 3 Eligible. OK.
- Keywords: all 165 read. None disapproved, none with Quality Score 1 or 2 (lowest is 3, in paused Daily Water). Most new keywords have no score yet. At least 3 enabled keywords are "Low search volume".
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) confirmed paused.
- Wording to decide: live Year-End Giving ads (Kidney Charity Donation and Year-End Tax-Deductible Giving) say "kidney donors", and Kidney Charity Donation has the keyword "kidney charity donation". Google shows them Eligible, but Lauren's wording rule says to avoid these. Left as is.
- 8:01 AM: Lauren's idea -> new RSA in Peptides ad group: "The Downside of Peptides" (+ Are Peptides Safe?, risks, ask your doctor) -> /health/are-peptides-safe. No product names.

## 2026-12-20 daily check (scheduled run, ~10:30 AM ET, look only)
- Gmail (last 4 days): only new Google email is the 7:02 AM ET "Ads disapproved (1)" for Health Tips (404), the same "Heart Healthy Foods List" ad the morning checkup already reported to Lauren. Nothing from Ad Grants support since Dec 15; no request from Google.
- Ads UI (684-224-8625): ACTIVE, no deactivation banner. Bell still shows "1 ad disapproved". Budgets $100 + $79 + $150 = $329/day.
- Dec 1-20: 906 impressions, **CTR 2.87%** (rule is 5%; about 26 clicks), 0 conversions, $170.71 of grant credit. Slightly lower than the 7:45 AM reading; same-day numbers still move. Heart Healthy Foods 403 / 4.22%; Daily Water (paused) 463 / 1.94%. No traffic yet on the living donor ads that were read.
- /health/heart-foods redirects to the working heart-healthy-foods page (checked in Chrome). Appeal still not submitted; needs Lauren's YES (asked in the morning email, with the second ads for Reduce Stress/Peptides and the Year-End wording).
- Not checked: keywords, sitelinks, and the ads further down the list (only the first 16 were read).
- No changes made in Google Ads (only the morning/night checkup task edits).

## 2026-12-20 night checkup (scheduled run, ~8:50 PM ET)
- **CHANGE: PAUSED ad group "Heart Healthy Foods"** (Health Tips). Lauren's fast rule: 494 impr / 19 clicks = **3.85% CTR** (was 4.22-4.29% this morning, now under 4%).
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK, no change.
- Dec 1-20: ~1,120 impressions, 31 clicks, **account CTR 2.77% (rule is 5%)**, 0 conversions, $190.62 of grant credit.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods (now paused) 494 / 19 / 3.85%; Daily Water (paused) 463 / 9 / 1.94%; Healthy Desserts 68 / 2 / 2.94%; Reduce Inflammation 36 / 0; Gut Health 35 / 1 / 2.86%; How to Donate a Kidney (paused) 8 / 0; Reduce Stress 5 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Live Longer Naturally 3 / 0; Foods to Live Longer 2 / 0; Become a Living Donor 2 / 0; Patient Stories, Donate to Charity, Kidney Charity Donation, Year-End Tax-Deductible Giving, Peptides 0.
- Watch next: Healthy Desserts ad "Healthy Dessert Recipes" 64 impr / 2 clicks (3.1%) - will hit the pause rule near 100 impr unless CTR improves. Reduce Inflammation 36 / 0 and Gut Health 35 / 1 also trending low.
- Ads (34 read): no disapproved ads among enabled ad groups. "How to Become a Living Donor" still Eligible (Limited, Clickbait). 2-ads rule: only Reduce Stress has 1 ad (Peptides now has 2).
- Sitelinks: 3, all Eligible. OK.
- Keywords (all 165 read): none disapproved, none with Quality Score 1 or 2 (lowest 3/10). 4 enabled keywords "Low search volume".
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2026-12-21 morning checkup (scheduled run, ~7:45 AM ET)
- **No changes made in Google Ads.** Nothing met a pause or budget rule.
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-21: 1,187 impressions, 35 clicks, **account CTR 2.95% (rule is 5%)**, 0 conversions, $241.04 of grant credit.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods (paused) 500 / 20 / 4.00%; Daily Water (paused) 463 / 9 / 1.94%; Healthy Desserts 86 / 3 / 3.49%; Reduce Inflammation 57 / 0 / 0%; Gut Health 51 / 1 / 1.96%; How to Donate a Kidney (paused) 8 / 0; Reduce Stress 7 / 1 / 14.29%; Live Longer Naturally 5 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Foods to Live Longer 2 / 0; Become a Living Donor 2 / 0; Patient Stories, Donate to Charity, Kidney Charity Donation, Year-End Tax-Deductible Giving, Peptides, James Ellsworth (paused) 0.
- Fast rule (~100+ impr, CTR under 4%): none yet. Closest: Healthy Desserts 86 / 3.49% (ad "Healthy Dessert Recipes" 82 / 3 = 3.66%) - pause next run if it passes ~100 and stays under 4%. Reduce Inflammation 57 / 0 and Gut Health 51 / 1 also heading for the rule.
- Ads (36 read): none disapproved. "How to Become a Living Donor" still Eligible (Limited, Clickbait). 2-ads rule: only Reduce Stress has 1 ad.
- Sitelinks: 3, all Eligible. OK.
- Keywords (all 165 read): none disapproved, none with Quality Score 1 or 2 (lowest 3/10). 8 keywords "Low search volume" (mostly in paused ad groups).
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt.

## 2026-12-21 ~8:25 AM ET (Lauren in chat: "change it now, asap")
- CHANGE: RE-ENABLED ad group "Heart Healthy Foods" (500 impr / 20 clicks = 4.0%; exact [heart healthy foods] = 8.89%).
- Search terms Dec 1-21: 873 impr / 27 clicks / 3.09%; no brand. Long-tail close variants drag CTR.
- Built landing page /health/raw-vegan-recipes (Lauren's hooks + amounts) for new "Raw Vegan Recipes" ad group.
- Replied to ChatGPT thread with data + plan (exact-match head terms, negatives, Raw Vegan Recipes group, callouts).
- ~8:40 AM (Lauren: "start with the healthy recipes", money not a factor): NEGATIVES added to Health Tips (25 broad: jobs, job, career, salary, pdf, near me, delivery, restaurant(s), menu, cookbook, pills, supplement(s), dog(s), cat, app, meme, lyrics, coupon, amazon, walmart, costco, calculator). 4 account CALLOUTS: Free Recipes & Tips / 501(c)(3) Nonprofit / Real Stories, Real People / Watch Free Videos.
- NEW AD GROUP "Raw Vegan Recipes" (Health Tips): 12 exact/phrase keywords (raw vegan recipes, oil free salad dressing, zucchini noodles recipe, hummus without chickpeas, oil free pesto, chia seed smoothie, etc.); RSA 7 headlines (Lauren's hooks) + 4 descriptions; final URL saveoneperson.org/health/raw-vegan-recipes. Google: "no policy issues". Eligible.
- Emailed Google Ad Grants support (case 4-0316000041441) asking which voluntary living-donor keywords are allowed + Clickbait fix (Lauren's request).

## 2026-12-21 daily check (scheduled run, ~10:30 AM ET)
- Gmail: Surya (Ad Grants support, Dec 21 9:10 AM ET, case 0-5793000041769) confirms account 684-224-8625 is "fully compliant", deactivation lifted, $10,000/month. This is a second confirmation of the Dec 15 reactivation (Rajani). No request from Google. Only other Google email: Dec 20 "Ads disapproved (1)" 404 on "Heart Healthy Foods List", already reported; this morning's checkup saw no disapproved ads.
- Ads UI (684-224-8625, Chrome): ACTIVE, no deactivation banner. Dec 1-21: 34 clicks, 1.2K impr, $234, avg CPC $6.89 shown (flag for the checkup task: routine says max CPC $2).
- No changes made (only the checkup task edits Google Ads). CHIEF_OF_STAFF already shows Ad Grants ACTIVE.

## 2026-12-21 night checkup (scheduled run, ~8:45 PM ET)
- **CHANGE: PAUSED ad groups "Reduce Inflammation" (118 impr / 0 clicks = 0%) and "Gut Health" (155 impr / 3 clicks = 1.94%)** in Health Tips. Lauren's fast rule (~100+ impr, CTR under 4%). Google confirmed "2 ad groups paused".
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK, no change.
- Dec 1-21: 1,596 impressions, 47 clicks, **account CTR 2.94% (rule is 5%)**, 0 conversions, ~$359 of grant credit. Two-thirds of the month gone; the month will very likely finish under 5% (1st month below).
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 598 / 24 / 4.01% (just above the line; ad "Heart Healthy Foods" 591 / 4.06%); Daily Water (paused) 463 / 9 / 1.94%; Healthy Desserts 159 / 9 / 5.66% (improved); Gut Health (now paused) 155 / 3 / 1.94%; Reduce Inflammation (now paused) 118 / 0; Live Longer Naturally 54 / 0 (watch, near the rule); Reduce Stress 26 / 1 / 3.85%; How to Donate a Kidney (paused) 8 / 0; Foods to Live Longer 6 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Become a Living Donor 2 / 0; Raw Vegan Recipes 1 / 0; Patient Stories, Donate to Charity, Kidney Charity Donation, Year-End Tax-Deductible Giving, Peptides, James Ellsworth (paused) 0.
- Ads: none disapproved. "How to Become a Living Donor" still Eligible (Limited, Clickbait). 2-ads rule gaps: Reduce Stress (1 ad) and Raw Vegan Recipes (1 ad, new this morning).
- Sitelinks: 3, all Eligible. Callouts: 4 added this morning.
- Keywords (all 177 read): none disapproved, none with Quality Score 1 or 2 (lowest 3/10; 29 scored). 4 "Low search volume" in enabled groups (Kidney Charity Donation x2, Year-End Tax-Deductible Giving, Become a Living Donor).
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2026-12-22 morning checkup (scheduled run, ~7:45 AM MT / 9:45 AM ET)
- **CHANGE: PAUSED ad group "Heart Healthy Foods"** (Health Tips). Lauren's fast rule: 625 impr / 24 clicks = **3.84% CTR** (was 4.01% last night). Its main ad "Heart Healthy Foods" is at 618 / 24 = 3.88%. This is the group re-enabled on Dec 21 at Lauren's request; it has now dropped under 4% again.
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK, no change.
- Dec 1-22: 1,653 impressions, 50 clicks, **account CTR 3.02% (rule is 5%)**, 0 conversions, $379.15 of grant credit.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods (now paused) 625 / 24 / 3.84%; Daily Water (paused) 463 / 9 / 1.94%; Healthy Desserts 182 / 12 / 6.59%; Gut Health (paused) 158 / 3 / 1.90%; Reduce Inflammation (paused) 117 / 0; Live Longer Naturally 56 / 0 (watch, near the rule); Reduce Stress 29 / 1 / 3.45%; How to Donate a Kidney (paused) 8 / 0; Foods to Live Longer 6 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Become a Living Donor 2 / 0; Raw Vegan Recipes 1 / 0; Patient Stories, Donate to Charity, Kidney Charity Donation, Year-End Tax-Deductible Giving, Peptides, James Ellsworth (paused) 0.
- Healthy Desserts is the only enabled group with real traffic still running. The other enabled groups get very few impressions.
- Ads (all 35 read): none disapproved. "How to Become a Living Donor" still Eligible (Limited, Clickbait). 2-ads rule gaps: Reduce Stress (1 ad) and Raw Vegan Recipes (1 ad).
- Sitelinks: 3, all Eligible. OK.
- Keywords (all 177 read): none disapproved, none with Quality Score 1 or 2 (lowest 3/10). "Not eligible: Low search volume" in enabled groups: "transplant patient charity", "donate to help kidney patients", "charity to donate to before year end", "give a kidney to a stranger".
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).
- ~10:05 AM ET (Lauren in chat: "Heart healthy food has the highest click rate. You should give it time. Don't pause it." / "give these things like a week"): **CHANGE: RE-ENABLED ad group "Heart Healthy Foods"** (628 impr / 24 clicks). Now Eligible.
- ~10:30 AM ET (Lauren in chat: "do healthy smoothie, do sugar-free desserts, no baked desserts. Let's give that a try." No cocoa/chocolate: "We don't have any healthy desserts with cocoa."):
  - NEW PAGES (commit 9d5a274, live 200): /health/healthy-smoothie-recipes, /health/sugar-free-desserts, /health/no-bake-desserts (tips + amounts already on the site: chia green smoothie, 2 cups berries sorbet, 1 cup pumpkin seeds + 1-2 bananas bites).
  - NEW AD GROUP "Healthy Smoothie Recipes" (Health Tips): 11 exact/phrase keywords (healthy smoothie recipes, green smoothie recipe, healthy breakfast smoothie, spinach smoothie recipe, etc.). 2 RSAs -> /health/healthy-smoothie-recipes. Google: no policy issues.
  - NEW AD GROUP "No-Bake Desserts" (Health Tips): 11 keywords (healthy no bake desserts, no bake desserts, no bake energy balls, date balls recipe, chia pudding recipe, no bake apple pie, etc.). 2 RSAs -> /health/no-bake-desserts. Google: no policy issues. (Google AI pre-filled the 2nd ad with "Find A Kidney Donor" and "guilt free"; all replaced before saving.)
  - NEW AD GROUP "Sugar-Free Desserts" (Health Tips): 11 keywords (sugar free desserts, desserts without sugar, no sugar desserts, banana ice cream recipe, berry sorbet recipe, etc.). Ad 1 **DISAPPROVED: "Dating and Companionship"** (automated; likely "sugar" + "sweet"/"treats" read as dating slang). Ad 2 reworded with no "sweet"/"treat" words: Google said no policy issues. Appeal of ad 1 NOT submitted (needs Lauren's OK).
  - Side effect: a campaign-level sitelink "Blog Posts" (existing asset) got attached to Health Tips during the ad saves (Under review). Left in place.
  - Still open (asked Lauren, not done): tighten Heart Healthy Foods to exact head terms; 2nd ads for Reduce Stress + Raw Vegan Recipes; change checkup to give new groups 7 days + exempt Heart Healthy Foods.

## 2026-12-22 Ad Grants watch (scheduled run, ~10:30 AM ET, look only)
- Account 684-224-8625: no deactivation banner; ads running (Dec 1-22: 1,709 impr, $392.87 grant credit). Only the generic "Improve account security" banner (not acted on). No "Confirm it's you".
- Gmail: Google Ads "Ads disapproved (1)" Dec 22 9:53 AM ET: 1 ad (Health Tips, "Dating and Companionship" = the Sugar-Free Desserts ad 1, already known) + 2 assets "Destination not working" (404).
- Assets page: 3 campaign-level sitelinks on Health Tips are Disapproved, 404 (all updated Dec 22 8:11 AM MT, i.e. attached during this morning's ad saves): "Blog Posts" -> saveoneperson.org/category/blogpost; "Media Articles" -> saveoneperson.org/category/media-articles; "Around The World" -> saveoneperson.org/around-the-world-in-a-year-with-tony-robbins. "Medical Miracles Needed" sitelink is Eligible. Old business logo assets still "Past Violation" (not new).
- No change made (this routine only looks). Suggested fix sent to Lauren for YES: remove those 3 broken sitelinks from Health Tips.
- Dec 21 Surya email (account compliant, $10k/month) already logged; no request from Google.

## 2026-12-22 ~12:00 PM ET fix (Lauren's standing rule: fix Grants problems, then tell her)
- PAUSED (not removed) the 3 broken campaign-level sitelinks on Health Tips that were Disapproved for 404: "Around The World", "Blog Posts", "Media Articles". Reversible: select them on Assets > Sitelink and Enable.
- Sugar-Free Desserts: only 1 ad shows (Eligible, 6 impr / 1 click); the "Dating and Companionship" ad no longer appears in the enabled/paused ads list. No change.
- Policy manager also shows an old "Baby Lydia Pennenberg" liver ad (Approved limited, Clickbait) — patient-name ad; NOT changed, flagged to Lauren.

## 2026-12-22 weekly growth task: NO Ads changes (ready-to-build ad group for the checkup task)
- Not touched: only the "morning and night checkup" task edits Google Ads (CHIEF_OF_STAFF rule, Nov 27), and Lauren said today to give new groups about a week. Build this when the checkup task/Lauren decides, in campaign **Health Tips** (health words, where Healthy Desserts runs at 6.6% CTR) or "SOP Grant - Living Kidney Donors":
- **Ad group "New Year Health Hacks"** -> final URL https://saveoneperson.org/blog/free-health-hacks-for-the-new-year (approved grant domain).
  - Phrase keywords (10): "healthy habits for the new year", "new year health tips", "simple healthy habits", "free health tips", "daily healthy habits", "healthy habits to start", "easy health hacks", "new year healthy lifestyle", "small healthy habits", "healthy morning habits". Consider exact match for the top 3 (account CTR rule).
  - RSA 1 headlines: 7 Free Health Hacks / Simple Healthy Habits / Start the New Year Healthy / Free Tips From Lauren / No Gym, No Pills, No Cost / Healthy New Year Habits / Small Habits, Big Results / Watch the Free Videos. Descriptions: "Seven free, simple health habits you can start this week. Watch Lauren's short videos." / "Personal tips, not medical advice. Plus one habit that can help save someone's life."
  - RSA 2 headlines: Try a Green Smoothie / How to Calm Stress Fast / Grow Sprouts at Home / Healthy Snacks to Make / Healthy Habits for 2027 / Easy Daily Health Tips / Save One Person Nonprofit. Descriptions: "Slow breathing, water, sprouts, daily movement and a green smoothie. Free tips, no cost." / "Free Health Hacks from Save One Person, a 501(c)(3) nonprofit. Read and watch now."
  - Avoid "sweet"/"treat"/"sugar" wording (Sugar-Free Desserts ad was disapproved as Dating today).

## 2026-12-22 ~12:05-12:25 PM ET (Lauren in chat)
- "yes pause lydia": PAUSED the old "How to Become a Living Donor" ad (Become a Living Kidney Donor) that carried the "Baby Lydia Pennenberg" patient-name content (Approved limited, Clickbait). Paused, not removed.
- "can we try deserts with no sugar and fruit deserts": no-sugar searches already covered by Sugar-Free Desserts group (desserts without sugar, no sugar desserts). NEW AD GROUP "Fruit Desserts" (Health Tips) -> https://saveoneperson.org/health/sugar-free-desserts, path /Fruit-Desserts. 10 phrase keywords (fruit desserts, healthy fruit desserts, fruit dessert recipes, easy fruit desserts, healthy desserts with fruit, frozen fruit desserts, fruit sorbet recipe, raw fruit desserts, simple fruit desserts, fruit based desserts). 1 RSA, 9 headlines, 2 descriptions; NO "sugar/sweet/treat" wording. Status Eligible right after save. Needs a 2nd ad later (2-ads rule).

## 2026-12-22 night checkup (scheduled run, ~8:45 PM ET)
- **No changes made in Google Ads.**
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-22: 2,158 impressions, 70 clicks, **account CTR 3.24% (rule is 5%)**, 0 conversions, $555.70 of grant credit. Up from 3.02% this morning.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 804 / 35 / 4.35% (back above 4%); Daily Water (paused) 463 / 9 / 1.94%; Healthy Desserts 273 / 13 / 4.76%; Gut Health (paused) 158 / 3 / 1.90%; **Healthy Smoothie Recipes (new today) 152 / 4 / 2.63%**; Reduce Inflammation (paused) 117 / 0; Live Longer Naturally 56 / 0; No-Bake Desserts 44 / 2 / 4.55%; Reduce Stress 35 / 1 / 2.86%; Sugar-Free Desserts 22 / 1 / 4.55%; How to Donate a Kidney (paused) 8 / 0; Raw Vegan Recipes 6 / 1; Fruit Desserts 6 / 0; Foods to Live Longer 6 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Become a Living Donor 2 / 0; Patient Stories, Donate to Charity, Kidney Charity Donation, Year-End Tax-Deductible Giving, Peptides, James Ellsworth (paused) 0.
- Fast rule: **Healthy Smoothie Recipes** is over it (152 impr, 2.63%; its ad "Green Smoothie Recipes" 137 / 3 = 2.19%). NOT paused: the group launched this morning and Lauren said today to "give these things like a week". Flagged to Lauren to decide (pause, or keep for a week).
- Ads (all read): none disapproved. 2-ads rule gaps: Reduce Stress (1), Raw Vegan Recipes (1), Become a Living Donor (1 enabled; the Clickbait ad is paused).
- Sitelinks: 3 account-level, all Eligible. The 3 broken Health Tips sitelinks (404) stay paused.
- Keywords (all 220 read): none disapproved, none with Quality Score 1 or 2 (lowest 3/10). Low search volume: "transplant patient charity", "donate to help kidney patients", "charity to donate to before year end", "give a kidney to a stranger".
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2026-12-23 ~7:00-7:15 AM ET (Lauren in chat: "bring our ads up to 5% before the end of the month")
- Dec 1-23 before changes: 2,277 impr / 77 clicks / 3.38% account CTR. Keywords over 5%: [foods for a healthy heart] 6.56%, "heart healthy foods" 5.50%, "healthy desserts" 5.00%, [green smoothie recipe] 15.4%, "how much water should i drink" 5.71%, "foods for gut health" 5.71%.
- PAUSED keywords (weak): "healthy smoothie recipes" (2.83%); Daily Water: [daily water intake], [how much water should i drink a day], [how much water should you drink a day], [how much water should i drink], "how much water should i drink a day", [how much water to drink a day], "how much water do i need", [how much water do i need], "how much water per day", [how much water per day], "daily water intake", "how much water to drink a day"; Gut Health: "how to improve gut health naturally".
- ENABLED ad groups Daily Water + Gut Health again; only live keywords there now: "how much water should i drink", "how much water should you drink a day" (10%), "foods for gut health".
- ADDED keywords: Healthy Desserts: "delicious healthy desserts", [delicious healthy desserts], [healthy dessert ideas], [easy healthy desserts] (Lauren asked for "delicious healthy desserts"). Healthy Smoothie Recipes: [green smoothie recipe for beginners], [easy green smoothie recipe], [green smoothie recipes]. Gut Health: [foods good for your gut], [best foods for gut health], [gut healthy foods], [benefits of sauerkraut], [is sauerkraut good for you]. No-Bake Desserts: [healthy apple pie], [healthy apple pie recipe], "healthy apple pie". Year-End Giving > Donate to Charity (Lauren's words): [donate to save a life], "donate to save a life", [best health charities to donate to], [charities that save lives], [tax deductible medical charities], [kidney disease charities], [organ transplant charities], [organ transplant charity].
- NEXT: new ad group "Find a Living Donor" (Become a Living Kidney Donor campaign) -> saveoneperson.org/blog/how-to-find-a-living-kidney-donor; kidney + liver patient searches. Lauren dislikes current donation ad wording; new donation headline ideas sent (to revisit). Cereal: needs a landing page first ("Forget the granola, this is much healthier" hook).
- 2026-12-23 ~7:20 AM: NEW AD GROUP "Find a Living Donor" (campaign Become a Living Kidney Donor) -> https://saveoneperson.org/blog/how-to-find-a-living-kidney-donor (page now has the free Kit guide link at top, Lauren: "bring them to our free thing"). 9 keywords: "how to find a living donor", [how to find a living donor], [need a kidney transplant], [need a liver transplant], "how to get a kidney transplant", [kidney transplant waiting list], [liver transplant waiting list], [how to find a kidney match], [how to ask someone for a kidney]. 1 RSA (10 headlines, 3 descriptions). Google: "no policy issues". Needs 2nd ad (2-ads rule).
- 2026-12-23 ~7:25 AM: NEW PAGE saveoneperson.org/health/healthy-cereal (Carolyn's buckwheat cereal spot, recipe tips). NEW AD GROUP "Healthy Cereal" (Health Tips) -> that page: [healthy cereal], "healthy cereal", [healthy breakfast cereal], [homemade cereal], [buckwheat cereal], [healthy granola alternative], [cereal with no added sugar]. 1 RSA, hook "Forget the Granola" (Lauren). Needs 2nd ad.
- 2026-12-23 ~7:30 AM (Lauren: "make the changes you suggested"): 2nd RSA added to Find a Living Donor (story/media angle; Google AI prefill fully replaced) and to Healthy Cereal (AI prefill had "Support Riyanshi Das" + "Find A Kidney Donor" - all replaced). Both saved.
- 2026-12-23 ~7:32 AM: Follow-up sent on Google Ad Grants thread [4-0316000041441] (msg 1a2a2dd4d45798fb) asking for review/exception for blocked donor keywords (living kidney donor, kidney donor, how to become a kidney donor, donate a kidney to a stranger, can I donate a kidney, kidney donation requirements, organ donation). The first ask was sent Dec 21 and not answered yet.
- Still to do: 2nd ads for Fruit Desserts, Reduce Stress, Raw Vegan Recipes, Become a Living Donor.
- 2026-12-23 ~7:40 AM (Lauren): checked donation search volumes in Keyword Planner (best charities to donate to 4,400; charities to donate to 4,400; kidney foundation donation 2,900 [NKF brand, skip]; donate in honor of someone 210; where to donate money 210; health charities 170; medical charities 170; nonprofit to donate to 110; kidney disease charities 40; donate to save a life / charities that save lives / organ transplant charities / charity for kidney patients 10; others too few). PAUSED 7 low ones added this morning (donate to save a life x2, best health charities to donate to, charities that save lives, tax deductible medical charities, organ transplant charities, organ transplant charity). ADDED to Donate to Charity: [where to donate money], "where to donate money", [health charities], [medical charities], [medical charities to donate to], [nonprofit to donate to]. NEW AD GROUP 'Give in Honor or Memory' (Year-End Giving) -> saveoneperson.org/honor-card: donate in honor of someone (exact+phrase), donate in honor of a loved one, donate in memory of someone, donate in memory of a loved one, donation in memory of loved one, memorial donation; 1 RSA (Lauren: in Judaism people donate in memory of a loved one who passed).

## 2026-12-23 morning checkup (scheduled run, ~7:45 AM MT / 9:45 AM ET)
- **CHANGE: PAUSED 2 keywords with low Quality Score** (rule: pause QS 1-2): [chia pudding recipe] (No-Bake Desserts, QS 1/10, 0 clicks) and [no sugar desserts] (Sugar-Free Desserts, QS 2/10, 1 click). Both were "Rarely shown (low Quality Score)". Google confirmed both Paused.
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK, no change.
- Dec 1-23: 2,299 impressions, 78 clicks, **account CTR 3.39% (rule is 5%)**, 0 conversions, ~$609 of grant credit. Reporting lags; this morning's keyword changes have not shown up yet.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 860 / 38 / 4.42%; Daily Water 463 / 9 / 1.94%; Healthy Desserts 293 / 14 / 4.78%; Healthy Smoothie Recipes 185 / 6 / 3.24%; Gut Health 162 / 3 / 1.85%; Reduce Inflammation (paused) 117 / 0; Live Longer Naturally 56 / 0; No-Bake Desserts 50 / 2 / 4.0%; Reduce Stress 38 / 1 / 2.63%; Sugar-Free Desserts 36 / 3 / 8.3%; Fruit Desserts 9 / 0; Foods to Live Longer 8 / 0; How to Donate a Kidney (paused) 8 / 0; Raw Vegan Recipes 6 / 1; Donate a Kidney to a Stranger (paused) 4 / 0; Become a Living Donor 2 / 0; Find a Living Donor, Healthy Cereal, Give in Honor or Memory, Donate to Charity, Kidney Charity Donation, Year-End Tax-Deductible Giving, Patient Stories, Peptides, James Ellsworth (paused) 0.
- Fast rule (~100+ impr, CTR < 4%): Daily Water (1.94%), Gut Health (1.85%), Healthy Smoothie Recipes (3.24%; ad "Green Smoothie Recipes" 167 / 2.99%) are under. **NOT paused**: Lauren re-enabled Daily Water + Gut Health at ~7:00 AM today with only their best keywords left, and reworked Smoothie keywords; she said "give these things like a week". Almost all of their impressions came from the keywords already paused. Flagged to Lauren.
- Ads (all 48 read): none disapproved. Only the old Lydia ad is "Paused, Policy (Clickbait)". 2-ads rule gaps (1 enabled ad): Daily Water, Reduce Stress, Raw Vegan Recipes, Become a Living Donor, Give in Honor or Memory. Fruit Desserts now has 2.
- Sitelinks: 3 account-level (Give a Year-End Gift, Success Stories, Become a Living Donor) + campaign-level "Medical Miracles Needed", all Eligible. OK.
- Keywords (all 272 read): none disapproved; QS 1-2 ones paused above. Some "Low search volume" as before.
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).
- 2026-12-23 ~8:00 AM: Heart Healthy Foods — added (Lauren's ask) "heart healthy food list" + [exact], "heart healthy foods list", "best foods for your heart" + [exact], "what foods are good for your heart" + [exact]; [foods good for your heart] enabled. Under review.

## 2026-12-23 ~10:25 AM ET (old "reactivation watch" routine trig_01Vfn8K6kpbL6FjB5DJezB2n, look-only)
- Gmail: no new Google Ads / Ad Grants mail since the Dec 22 policy emails and Dec 21 Surya reactivation email (all already logged). No request from Google.
- Account is ACTIVE (per Dec 21 email and this morning's checkup). This routine's stored prompt still describes the Nov 17 deactivation, so it is outdated; only the morning/night checkup (trig_01B5URwTcKKrJe7EdzgtcMef) changes Google Ads. No changes made; browser not opened (checkup looked ~40 min earlier). Asked Lauren whether to turn this old routine off.

## 2026-12-23 night checkup (scheduled run, ~8:45 PM ET)
- **No changes made in Google Ads.**
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-23: 2,646 impressions, 96 clicks, **account CTR 3.63% (rule is 5%)**, 0 conversions, $811.79 of grant credit. Up from 3.39% this morning. Reaching 5% for December would need roughly 6%+ CTR on everything for the last 8 days.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 958 / 43 / 4.49%; Daily Water 549 / 13 / 2.37%; Healthy Desserts 317 / 15 / 4.73%; Healthy Smoothie Recipes 209 / 6 / 2.87%; Gut Health 185 / 5 / 2.70%; Reduce Inflammation (paused) 117 / 0; Sugar-Free Desserts 87 / 7 / 8.05%; No-Bake Desserts 76 / 4 / 5.26%; Live Longer Naturally 56 / 0; Reduce Stress 47 / 1 / 2.13%; Fruit Desserts 11 / 0; Foods to Live Longer 9 / 0; How to Donate a Kidney (paused) 8 / 0; Raw Vegan Recipes 7 / 1; Donate a Kidney to a Stranger (paused) 4 / 0; Healthy Cereal 2 / 0; Become a Living Donor, Find a Living Donor, Patient Stories, Donate to Charity, Kidney Charity Donation, Give in Honor or Memory, Year-End Tax-Deductible Giving, Peptides, James Ellsworth (paused) 0.
- Since this morning's keyword cleanup: Daily Water +86 impr / +4 clicks (4.7%), Gut Health +23 / +2 (8.7%), Heart Healthy Foods +98 / +5 (5.1%), Smoothie +24 / 0.
- Fast rule (~100+ impr, CTR < 4%): Daily Water, Gut Health, Healthy Smoothie Recipes (and their main ads) are under on month totals. **NOT paused**: Lauren reworked/re-enabled them this morning and said "give these things like a week"; most of their weak impressions came from keywords already paused, and Daily Water/Gut Health are above 4% since the cleanup. Flagged to Lauren again.
- Ads: none disapproved (old Lydia ad stays Paused, Clickbait). 2-ads rule gaps (1 enabled ad): Daily Water, Reduce Stress, Raw Vegan Recipes, Become a Living Donor, Give in Honor or Memory.
- Sitelinks: 3 account-level (Give a Year-End Gift, Success Stories, Become a Living Donor) + campaign "Medical Miracles Needed", all Eligible. OK.
- Keywords (all 279 read): none disapproved; QS 1-2 only [chia pudding recipe] (1/10) and [no sugar desserts] (2/10), both already paused this morning. Low search volume: "transplant patient charity", "donate to help kidney patients", "charity to donate to before year end", "give a kidney to a stranger", [how to ask someone for a kidney].
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2026-12-23 ~10:35 PM ET (Lauren in chat: "Let's make it happen" on reaching 5% for December)
- **PAUSED ad group: Healthy Smoothie Recipes** (month 209 / 6 / 2.87%; 0 clicks from 24 impr since this morning). Lauren was offered this pause and said go. Do NOT turn back on in December.
- **PAUSED keyword: "how to improve gut health"** (phrase, Gut Health; ~101 impr, 1 click, 0.99%). Fast rule. "foods for gut health" (6.98%) stays on.
- Kept: Daily Water, Heart Healthy Foods, all dessert groups. Budgets unchanged ($329/day).
- Target for Dec 24-31: about 6.3% CTR at ~350 impr/day gets December to 5%.
- November account CTR shows 0.00% with 0 clicks, so December should not be treated as a "safe" low month under the two-months-in-a-row rule.
- Second ads for Daily Water etc. must be shown to Lauren before going in.
- **~10:58 PM ET: NEW 2nd RSA in Daily Water** (daily-water-ad-1223.csv, 1 change, 0 errors), Lauren's idea, OK'd in chat. H: How Much Water Should I Drink? / Half Your Weight in Ounces? / What Experts Really Say / Are You Drinking Enough? / Cups a Day for Women and Men. Goes to /health/how-much-water-should-i-drink-a-day, which now answers the "half your weight" rule (live, checked). Daily Water now meets the 2-ads rule. CHECK in the morning: approved?
- Still need a 2nd ad (show Lauren first): Reduce Stress, Raw Vegan Recipes, Become a Living Donor, Give in Honor or Memory.

## 2026-12-24 morning checkup (scheduled run, ~7:45 AM MT / 9:45 AM ET)
- **No changes made in Google Ads.**
- **WEBSITE DOWN**: saveoneperson.org pages show Vercel "Deployment Paused" (checked /health/how-much-water-should-i-drink-a-day ~9:55 AM ET). Every ad click lands on a dead page; Google may disapprove ads for "Destination not working". Campaigns NOT paused (not a checkup rule); flagged to Lauren to decide (pause all 3 campaigns until the site is back, or leave running).
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-24: 2,665 impressions, 98 clicks, **account CTR 3.68% (rule is 5%)**, 0 conversions, $821.32 of grant credit. Reporting lags (only ~19 impr since last night's run).
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 961 / 44 / 4.58%; Daily Water 557 / 14 / 2.51%; Healthy Desserts 318 / 15 / 4.72%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; Gut Health 188 / 5 / 2.66%; Reduce Inflammation (paused) 117 / 0; Sugar-Free Desserts 91 / 7 / 7.69%; No-Bake Desserts 76 / 4 / 5.26%; Live Longer Naturally 56 / 0; Reduce Stress 47 / 1 / 2.13%; Fruit Desserts 11 / 0; Foods to Live Longer 9 / 0; How to Donate a Kidney (paused) 8 / 0; Raw Vegan Recipes 7 / 1; Donate a Kidney to a Stranger (paused) 4 / 0; Become a Living Donor 2 / 0; Healthy Cereal 2 / 0; Find a Living Donor, Patient Stories, Donate to Charity, Kidney Charity Donation, Give in Honor or Memory, Year-End Tax-Deductible Giving, Peptides, James Ellsworth (paused) 0.
- Since the Dec 23 morning keyword cleanup: Daily Water 94 impr / 5 clicks (5.3%), Gut Health 26 / 2 (7.7%).
- Fast rule: Daily Water and Gut Health (and their main ads, 2.34% / 2.73%) are under 4% on month totals. **NOT paused** (same call as last 3 runs): Lauren's "give these a week" after the Dec 23 rework, and both are above 5% since the cleanup. Heart Healthy Foods' new ad "Heart Healthy Foods List" 44 / 1 (2.27%) - under 100 impr, watch. Live Longer Naturally ad 55 / 0 - watch.
- Ads (49 read): none disapproved. Old Lydia ad stays Paused (Clickbait). **New Daily Water ad #2 is Eligible (approved)**; Daily Water now meets the 2-ads rule. 2-ads gaps (1 enabled ad): Reduce Stress, Raw Vegan Recipes, Become a Living Donor, Give in Honor or Memory.
- Sitelinks: 3 account-level (Give a Year-End Gift, Success Stories, Become a Living Donor), all Eligible. OK.
- Keywords (all 279 read): none disapproved; QS 1-2 only [chia pudding recipe] (1/10) and [no sugar desserts] (2/10), already paused. Low search volume: "transplant patient charity", "donate to help kidney patients", "charity to donate to before year end", "give a kidney to a stranger", [how to ask someone for a kidney].
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2026-12-24 ~10:25 AM ET (old "reactivation watch" routine trig_01Vfn8K6kpbL6FjB5DJezB2n, look-only)
- Gmail: no new Google Ads / Ad Grants mail since the Dec 22 policy email (already logged). No request from Google.
- Account is ACTIVE (Dec 21 reactivation; this morning's checkup). This routine's prompt is outdated; the morning/night checkup handles Google Ads. No changes made; browser not opened (checkup looked ~40 min earlier). Website-down issue already flagged by this morning's checkup. Asked Lauren again whether to turn this old routine off.

## 2026-12-24 night checkup (scheduled run, ~8:45 PM ET)
- **No changes made in Google Ads** (only added the Quality Score column to the Health Tips keyword table view, display only).
- **Website is back up**: saveoneperson.org pages load again (water, heart foods, sugar-free desserts, healthy cereal, find a living donor, honor card, home all 200 OK ~9:15 PM ET). This morning's "Deployment Paused" problem is fixed.
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-24: 2,819 impressions, 104 clicks, **account CTR 3.69% (rule is 5%)**, 0 conversions, $868.19 of grant credit. Since this morning: +154 impr / +6 clicks (3.9%). Getting December to 5% would now need ~8%+ CTR on everything for the last 7 days; very unlikely.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 1,008 / 47 / 4.66%; Daily Water 606 / 16 / 2.64%; Healthy Desserts 331 / 15 / 4.53%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; Gut Health 201 / 5 / 2.49%; Reduce Inflammation (paused) 117 / 0; Sugar-Free Desserts 108 / 7 / 6.48%; No-Bake Desserts 84 / 5 / 5.95%; Live Longer Naturally 56 / 0; Reduce Stress 50 / 1 / 2.0%; Fruit Desserts 12 / 0; Foods to Live Longer 11 / 0; How to Donate a Kidney (paused) 8 / 0; Raw Vegan Recipes 7 / 1; Donate a Kidney to a Stranger (paused) 4 / 0; Healthy Cereal 3 / 0; Become a Living Donor 2 / 0; Find a Living Donor, Patient Stories, Donate to Charity, Kidney Charity Donation, Give in Honor or Memory, Year-End Tax-Deductible Giving, Peptides, James Ellsworth (paused) 0.
- Since the Dec 23 morning keyword cleanup: Daily Water 143 impr / 7 clicks (4.9%), Gut Health 39 / 2 (5.1%). All live keywords with 40+ impr are above 4% (best: [foods for a healthy heart] 6.70%, "heart healthy foods" 5.98%, "how much water should i drink" 5.52%).
- Fast rule: Daily Water and Gut Health (main ads "How Much Water a Day?" 598 / 14 = 2.34%, "How to Improve Gut Health" 196 / 5 = 2.55%) are under 4% on month totals. **NOT paused** (same call as last 4 runs): Lauren's "give these a week" after the Dec 23 rework, and both are near/above 5% since the cleanup. Reduce Stress 50 / 1 and Live Longer Naturally ad 55 / 0 are under 100 impr - watch.
- Ads (49 read): none disapproved. Old Lydia ad stays Paused (Clickbait), which is why Become a Living Donor shows "Some ads limited by policy". 2-ads gaps (1 enabled ad): Reduce Stress, Raw Vegan Recipes, Become a Living Donor, Give in Honor or Memory.
- Sitelinks: 3 account-level (Give a Year-End Gift, Success Stories, Become a Living Donor), all Eligible. OK.
- Keywords (all 279 read): none disapproved; QS 1-2 only [chia pudding recipe] (1/10) and [no sugar desserts] (2/10), already paused. Low search volume: [how to ask someone for a kidney], "give a kidney to a stranger" plus the Year-End low-volume ones.
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2026-12-25 morning checkup (scheduled run, ~7:45 AM MT / 9:45 AM ET)
- **No changes made in Google Ads.**
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-25: 2,953 impressions, 108 clicks, **account CTR 3.66% (rule is 5%)**, 0 conversions, $911.48 of grant credit. Since last night: +134 impr / +4 clicks (3.0%). December 5% is out of reach now (would need ~9%+ CTR on everything for the last 6 days). Focus is January.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 1,032 / 48 / 4.65%; Daily Water 662 / 17 / 2.57%; Healthy Desserts 341 / 16 / 4.69%; Gut Health 221 / 5 / 2.26%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; Sugar-Free Desserts 120 / 8 / 6.67%; Reduce Inflammation (paused) 117 / 0; No-Bake Desserts 93 / 5 / 5.38%; Live Longer Naturally 56 / 0; Reduce Stress 52 / 1 / 1.92%; Fruit Desserts 12 / 0; Foods to Live Longer 11 / 0; How to Donate a Kidney (paused) 8 / 0; Raw Vegan Recipes 7 / 1; the rest under 5 impr.
- Since the Dec 23 morning keyword cleanup: Daily Water 199 impr / 8 clicks (4.0%); Gut Health 59 / 2 (3.4%, and 20 impr / 0 clicks since last night - slipping). New Daily Water ad "How Much Water Should I Drink?" 13 / 2 (15.4%).
- Fast rule: Daily Water and Gut Health (main ads "How Much Water a Day?" 649 / 15 = 2.31%, "How to Improve Gut Health" 214 / 5 = 2.34%) are under 4% on month totals. **NOT paused** (same call as last 5 runs, Lauren's "give these a week" from Dec 23 runs to ~Dec 30). Flagged: Gut Health is now under 4% even since the cleanup; suggest pausing it if it doesn't pick up by Dec 27. Watch (under 100 impr): Reduce Stress 52 / 1, "Heart Healthy Foods List" ad 49 / 1 (2.04%), Live Longer Naturally 56 / 0.
- Ads (49 read): none disapproved. Old Lydia ad stays Paused (Clickbait). 2-ads gaps (1 enabled ad): Reduce Stress, Raw Vegan Recipes, Become a Living Donor, Give in Honor or Memory.
- Sitelinks: 3 account-level (Give a Year-End Gift, Success Stories, Become a Living Donor), all Eligible. OK. (Old disapproved sitelinks only in paused old campaigns.)
- Keywords (all 289 read, up from 279; new ones are in Give in Honor or Memory): none disapproved; QS 1-2 only [chia pudding recipe] (1/10) and [no sugar desserts] (2/10), already paused. Low search volume: "charity in memory of a loved one", "elevate a soul", "elevate the soul of a loved one", "how to elevate the soul of a departed loved one", "donate in memory of someone who passed away", "give a kidney to someone in need", "long term effects of giving a kidney", "giving a kidney to a stranger", "give a kidney to a stranger", [how to ask someone for a kidney], plus the Year-End ones.
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).
- 2026-12-25 ~10:30 AM ET (Lauren in chat: colon health instead of gut health): Keyword Planner check only, nothing added to campaigns (draft plan "Plan from Dec 25, 2026, 6 AM" created by the tool). US monthly searches: colon health 1,300; best foods for colon health 880; foods for colon health 880; foods for a healthy colon 720; healthy colon diet 320; foods good for your colon 260; how to keep your colon healthy 170; how to improve colon health 140; colon health tips 10; high fiber foods for colon / natural ways to keep your colon clean too few to show; high fiber foods 1M (very broad). Lauren asked about "how to prevent cancer": advised against (account rule bans "cancer"; health-claim policy risk).

## 2026-12-25 old deactivation-watch routine (~10:25 AM ET)
- Gmail: no new Google Ads / Ad Grants mail since the Dec 22 policy email (already logged). No request from Google.
- Account is ACTIVE (reactivated Dec 21); this morning's checkup already covered it. No changes made; browser not opened.

## 2026-12-25 night checkup (scheduled run, ~8:45 PM ET)
- **No changes made in Google Ads by this run.**
- **Found in Change history, not logged by whoever made them** (save1person1@gmail.com, Dec 25 ~11:15-11:25 AM ET, after the colon-health chat): PAUSED ad groups **Daily Water** and **Live Longer Naturally**; paused 2 phrase keywords and added 5 exact ones in Health Tips (Gut Health now has "foods for gut health" and "how to improve gut health" paused; new exacts like [is sauerkraut good for you], [benefits of sauerkraut], [foods to heal your gut]); NEW AD GROUP **Free Healthy Recipes** (Health Tips) with 2 RSAs ("Free Healthy Recipes | Fresh, Easy, No Stove Needed..." and "Free Healthy Recipes Online...") and 4 exact keywords ([free healthy recipes], [healthy recipes free], [free easy healthy recipes], [free healthy recipes online]), all Eligible; 2 new RSAs "You Have a Spare. Share It. | Become a Living Kidney Donor..." added PAUSED in the paused old groups How to Donate a Kidney / Donate a Kidney to a Stranger (Pending review; headline uses "Kidney Donor", against our wording rule - leave paused); 1 RSA edited in Give in Honor or Memory (old version paused, new "Elevate a Loved One's Soul" ad Eligible).
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-25: 3,090 impressions, 113 clicks, **account CTR 3.66% (rule is 5%)**, 0 conversions, $970.97 of grant credit. Since this morning: +137 impr / +5 clicks (3.6%). December will end under 5%.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 1,056 / 49 / 4.64%; Daily Water (paused today) 689 / 18 / 2.61%; Healthy Desserts 367 / 16 / 4.36%; Gut Health 241 / 7 / 2.90%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; Sugar-Free Desserts 140 / 8 / 5.71%; Reduce Inflammation (paused) 117 / 0; No-Bake Desserts 109 / 6 / 5.50%; Live Longer Naturally (paused today) 56 / 0; Reduce Stress 53 / 1 / 1.89%; Foods to Live Longer 13 / 0; Fruit Desserts 12 / 0; How to Donate a Kidney (paused) 8 / 0; Raw Vegan Recipes 7 / 1; Healthy Cereal 5 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Become a Living Donor 2 / 0; Brand (paused campaign) 2 / 1; Find a Living Donor, Patient Stories, Donate to Charity, Kidney Charity Donation, Give in Honor or Memory, Year-End Tax-Deductible Giving, Peptides, Free Healthy Recipes, James Ellsworth (paused) 0.
- Fast rule: only enabled group/ad over ~100 impr and under 4% is **Gut Health** (241 / 7 = 2.90%; ad "How to Improve Gut Health" 233 / 7 = 3.00%). **NOT paused**: Lauren's "give these a week" (to ~Dec 30), and since the Dec 23 cleanup it is 79 impr / 4 clicks = 5.1% (+20 impr / +2 clicks today). Watch (under 100 impr): "Heart Healthy Foods List" ad 52 / 1 (1.92%), Reduce Stress 53 / 1, "Healthy No-Bake Desserts" ad 32 / 1.
- Ads (53 read): none disapproved. Old Lydia ad stays Paused (Clickbait). 2-ads gaps (1 enabled ad): **Reduce Stress, Raw Vegan Recipes, Become a Living Donor** (Give in Honor or Memory now has 2 enabled; Free Healthy Recipes has 2). Note: enabled Year-End ads "Give a Year-End Miracle | Help Find Living Kidney Donors" (in Kidney Charity Donation and Year-End Tax-Deductible Giving) use "Kidney Donors" in a headline; Google approved them, but it's against our wording rule - flagged, not changed.
- Sitelinks: 3 account-level (Give a Year-End Gift 951 / 4.73%, Success Stories 924 / 4.44%, Become a Living Donor 517 / 5.42%), all Eligible. OK.
- Keywords (all 298 read, up from 289): none disapproved; QS 1-2 only [chia pudding recipe] (1/10) and [no sugar desserts] (2/10), already paused. Low search volume: "river guide kidney", [tax deductible medical charities], the 5 Give in Honor or Memory phrases, "transplant patient charity", "donate to help kidney patients", "charity to donate to before year end", [how to ask someone for a kidney], "give a kidney to a stranger" and the kidney phrases in the paused old groups.
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2026-12-26 old deactivation-watch routine (~10:25 AM ET)
- Gmail: no new Google Ads / Ad Grants mail in the last 2 days. No request from Google.
- Account is ACTIVE (reactivated Dec 21); the morning/night checkup handles Google Ads. No changes made; browser not opened.

(Copied from branch main, where the morning run pushed it by mistake:)
## 2026-12-26 morning checkup (scheduled run, ~7:45 AM MT / 9:45 AM ET)
- **No changes made in Google Ads by this run.**
- **Found in Change history, not logged by whoever made them** (save1person1@gmail.com, Dec 26 ~2:41-3:31 AM MT / 4:41-5:31 AM ET): PAUSED ad group **Reduce Stress** (58 / 1 = 1.72%); NEW AD GROUP **Healthy Ice Cream** (Health Tips) with 3 RSAs ("Healthy Ice Cream", "Healthy Ice Cream Recipe", "Healthy Ice Cream for Kids") + 4 exact keywords, all Eligible; new RSA "7 Foods for a Healthy Heart" in Heart Healthy Foods (+1 exact keyword), Eligible; new RSA "1-Ingredient Ice Cream" in Sugar-Free Desserts, then edited and now Paused. Ad wording checked: no banned words.
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-26: 3,145 impressions, 113 clicks, **account CTR 3.59% (rule is 5%)**, 0 conversions, $970.97 of grant credit. Since last night: +55 impr / 0 clicks (overnight reporting lag likely). December will end under 5% (would need ~11% CTR the last 5 days). Focus is January.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 1,077 / 49 / 4.55%; Daily Water (paused) 689 / 18 / 2.61%; Healthy Desserts 374 / 16 / 4.28%; Gut Health 247 / 7 / 2.83%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; Sugar-Free Desserts 151 / 8 / 5.30%; Reduce Inflammation (paused) 117 / 0; No-Bake Desserts 112 / 6 / 5.36%; Reduce Stress (paused overnight) 58 / 1 / 1.72%; Live Longer Naturally (paused) 56 / 0; Foods to Live Longer 16 / 0; Fruit Desserts 12 / 0; How to Donate a Kidney (paused) 8 / 0; Raw Vegan Recipes 7 / 1; Healthy Cereal 6 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Become a Living Donor 2 / 0; the rest (incl. Healthy Ice Cream, Free Healthy Recipes, Patient Stories, Find a Living Donor, all Year-End groups, Peptides) 0.
- Fast rule: only enabled group/ad over ~100 impr and under 4% is still **Gut Health** (247 / 7 = 2.83%; ad "How to Improve Gut Health" 239 / 7 = 2.93%). **NOT paused** (same call as last 6 runs): Lauren's "give these a week" (to ~Dec 30); since the Dec 23 cleanup it is ~85 impr / 4 clicks = 4.7%. Watch (under 100 impr): "Heart Healthy Foods List" ad 53 / 1 (1.89%), "Healthy No-Bake Desserts" ad 33 / 1 (3.03%), "Sugar-Free Desserts" ad 52 / 2 (3.85%). Keyword "sugar free desserts" ~79 impr / 3 (3.8%) - watch.
- Ads (58 read): none disapproved. Old Lydia ad stays Paused (Clickbait). 2-ads gaps (1 enabled ad): **Raw Vegan Recipes, Become a Living Donor** (Reduce Stress gap gone - group paused). Year-End "Give a Year-End Miracle" ads still use "Kidney Donors" in a headline (approved by Google, against our wording rule) - flagged again, not changed.
- Sitelinks: 3 account-level (Give a Year-End Gift 965 / 4.66%, Success Stories 944 / 4.34%, Become a Living Donor 529 / 5.29%), all Eligible. OK.
- Keywords (all 303 read, up from 298): none disapproved; QS 1-2 only [chia pudding recipe] (1/10) and [no sugar desserts] (2/10), already paused. Low search volume: [tax deductible medical charities], the 5 Give in Honor or Memory phrases, "transplant patient charity", "donate to help kidney patients", "charity to donate to before year end", [how to ask someone for a kidney], "give a kidney to a stranger".
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2026-12-26 night checkup (scheduled run, ~8:45 PM ET)
- **No changes made in Google Ads.** (Set the Ad groups / Ads / Keywords tables to show 500 rows; display only.)
- Note: this morning's checkup entry was pushed to branch `main` (stale) instead of `master`; copied above.
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-26: 3,299 impressions, 125 clicks, **account CTR 3.79% (rule is 5%)**, 0 conversions, $1,015.34 of grant credit. Since last night: +209 impr / +12 clicks (5.7%); since this morning +154 / +12 (7.8%) - best day in a while. December still ends under 5%.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 1,168 / 53 / 4.54%; Daily Water (paused) 688 / 18 / 2.62%; Healthy Desserts 393 / 19 / 4.83%; Gut Health 260 / 7 / 2.69%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; Sugar-Free Desserts 181 / 12 / 6.63%; No-Bake Desserts 124 / 6 / 4.84%; Reduce Inflammation (paused) 117 / 0; Reduce Stress (paused) 58 / 1; Live Longer Naturally (paused) 56 / 0; Foods to Live Longer 17 / 0; Fruit Desserts 12 / 0; Raw Vegan Recipes 10 / 2 / 20%; Healthy Cereal 8 / 0; How to Donate a Kidney (paused) 8 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Become a Living Donor 2 / 0; Brand (paused) 2 / 1; all others (Healthy Ice Cream, Free Healthy Recipes, Patient Stories, Find a Living Donor, Year-End groups, Peptides) 0. Become a Living Kidney Donor campaign shows 14 impr / 0 clicks.
- Fast rule: only enabled group/ad over ~100 impr and under 4% is still **Gut Health** (260 / 7 = 2.69%; ad "How to Improve Gut Health" 252 / 7 = 2.78%). **NOT paused** (same call as last 7 runs): Lauren's "give these a week" (to ~Dec 30); since the Dec 23 cleanup ~98 impr / 4 clicks = ~4.1% (0 clicks on +13 impr today). If it gets no click by the Dec 27 night run it falls under 4% since cleanup too - suggest pausing then. Watch (under 100 impr): "Heart Healthy Foods List" ad 62 / 1 (1.61%), "Sugar-Free Desserts" ad 68 / 2 (2.94%), "Healthy No-Bake Desserts" ad 36 / 1 (2.78%).
- Ads (58 read): none disapproved. Old Lydia ad stays Paused (Clickbait). 2-ads gaps (1 enabled ad): **Raw Vegan Recipes, Become a Living Donor**. Year-End "Give a Year-End Miracle" ads still say "Kidney Donors" in a headline (approved, against our wording rule) - flagged again, not changed.
- Sitelinks: 3 account-level (Give a Year-End Gift 988 / 4.76%, Success Stories 980 / 4.39%, Become a Living Donor 553 / 5.61%), all Eligible. OK.
- Keywords (all 303 read): none disapproved; no banned words in enabled keywords; QS 1-2 only [chia pudding recipe] (1/10) and [no sugar desserts] (2/10), already paused. Low search volume: the 5 Give in Honor or Memory phrases, "transplant patient charity" and the other Year-End/kidney phrases (same as this morning).
- Change history: nothing new since this morning's run (latest change Dec 26 3:31 AM MT, already logged).
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2026-12-26 ~10:40 PM ET (Lauren in chat: "We still have 5 days. Make them count.")
- PAUSED ad group **Gut Health** (Health Tips): 262 impr / 7 clicks = 2.67%, the only enabled group over 100 impr under 4%. Lauren's earlier "give these a week" superseded by tonight's ask.
- Projection given to Lauren: if every day to Dec 31 matches Dec 26 (~154 impr / 12 clicks), December ends ~4,107 impr / 185 clicks = ~4.5% CTR (still under 5%), ~$1,230 of grant used.
- Not done (small effect, ads list virtualized): pausing weak single ads under 100 impr (Heart Healthy Foods List, Sugar-Free Desserts, Healthy No-Bake Desserts) - next checkup to review.
- ~10:55 PM ET (Lauren: "put 2 fantastic ads that will bring in 11%"): in **Sugar-Free Desserts** (best group with volume; its "Desserts Without Sugar" ad is 8.85%) PAUSED the weak ad "Sugar-Free Desserts | Desserts With No Added Sugar..." (69 / 2 = 2.9%) to make room, and ADDED 2 RSAs (15 headlines / 4 descriptions each, final URL /health/sugar-free-desserts, path health/sugar-free): Ad A "Sugar-Free Desserts / No White Sugar. All Flavor. / Banana Ice Cream, No Sugar..."; Ad B "Craving Something Sweet? / Real Fruit, Real Flavor / Desserts Without Sugar...". Google: no policy issues. Group now has 3 enabled RSAs.
- Lauren asked about inflammation: Reduce Inflammation group exists (page /health/how-to-reduce-inflammation-naturally), paused (117 / 0). Asked about eczema/acne foods: no page yet; suggested for January.

## 2026-12-27 morning checkup (scheduled run, ~7:45 AM MT / 9:45 AM ET)
- **No changes made in Google Ads.**
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-27: 3,381 impressions, 129 clicks, **account CTR 3.82% (rule is 5%)**, 0 conversions, $1,042.99 of grant credit. Since last night: +82 impr / +4 clicks (~4.9%). December still ends under 5%.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 1,200 / 55 / 4.58%; Daily Water (paused) 688 / 18 / 2.62%; Healthy Desserts 403 / 19 / 4.71%; Gut Health (paused last night) 262 / 7 / 2.67%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; Sugar-Free Desserts 191 / 13 / 6.81%; No-Bake Desserts 135 / 7 / 5.19%; Reduce Inflammation (paused) 117 / 0; Reduce Stress (paused) 58 / 1; Live Longer Naturally (paused) 56 / 0; Foods to Live Longer 17 / 0; Fruit Desserts 12 / 0; Raw Vegan Recipes 12 / 2; Healthy Cereal 8 / 0; How to Donate a Kidney (paused) 8 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Become a Living Donor 2 / 0; all others 0.
- Fast rule: no enabled ad group or ad over ~100 impr is under 4% (Gut Health now paused). Enabled ads over 100: "Heart Healthy Foods" 1,096 / 52 (4.7%), "Healthy Dessert Recipes" 390 / 18 (4.6%), "Desserts Without Sugar" 114 / 10 (8.8%). Watch (under 100): "Heart Healthy Foods List" 63 / 1 (1.6%), "7 Foods for a Healthy Heart" 41 / 2 (4.9%), "No-Bake Dessert Recipes" 97 / 6 (6.2%).
- Ads: none disapproved. The 2 new Sugar-Free Desserts ads (added last night) are Eligible. 2-ads gaps (1 enabled ad): **Raw Vegan Recipes, Become a Living Donor** (unchanged). Year-End "Give a Year-End Miracle" ads still say "Kidney Donors" in a headline (approved, against our wording rule) - flagged, not changed.
- Sitelinks: 3 account-level (Give a Year-End Gift 995 / 4.82%, Success Stories 992 / 4.33%, Become a Living Donor 562 / 5.52%), all Eligible. OK.
- Keywords (all 303 read): none disapproved; no banned words; QS 1-2 only [chia pudding recipe] and [no sugar desserts], already paused.
- Change history: nothing new since last night's logged changes (latest Dec 26 7:44 PM MT, the 2 Sugar-Free ads).
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2026-12-27 ~10:15 AM ET (Lauren: "build it and put it up and take down the ones with a low click rate ... get over 5%")
- Overnight Dec 26 10:40 PM -> Dec 27 10 AM: +58 impr / +7 clicks (12% CTR). Month now 3,395 / 132 = 3.89% (was 3.79%).
- NEW PAGE live: https://saveoneperson.org/health/easy-gluten-free-meals (added to src/lib/healthTopics.ts in Lauren's fork save1person1-cell via GitHub web editor; the live site deploys from the fork, NOT this repo). Keyword Planner (US): easy gluten free meals 4,400/mo, gluten free dairy free snacks 4,400, gluten free treats 3,600, list of gluten free foods and snacks 2,400, naturally gluten free foods 1,300, gluten free healthy foods 70. Brand/product terms (crackers 40,500 etc.) skipped.
- NEW AD GROUP "Gluten-Free Meals" (Health Tips): 11 phrase/exact keywords (easy gluten free meals, naturally gluten free foods, list of gluten free foods, gluten free foods list, gluten free healthy foods, gluten free meal ideas, gluten free dairy free snacks, easy gluten free recipes, foods that are gluten free); 1 RSA, 15 headlines / 4 descriptions, path health/gluten-free.
- PAUSED ad groups with 0 clicks: Foods to Live Longer (17/0), Fruit Desserts (12/0), Healthy Cereal (8/0).
- PAUSED weak ads: Heart Healthy Foods List (64/1 = 1.6%; group keeps main 4.99% ad + 7 Foods 4.88%), Healthy No-Bake Desserts (38/1 = 2.6%; group keeps No-Bake Dessert Recipes 6.12%).
- Enabled now: Heart Healthy Foods 4.80%, Healthy Desserts 4.70%, Sugar-Free Desserts 6.74%, No-Bake 5.15%, Raw Vegan 16.7%, Gluten-Free Meals (new).

## 2026-12-27 ~10:22 AM (old "reactivation watch" routine trig_01Vfn8K6kpbL6FjB5DJezB2n)
- Gmail: no new Google Ads / Ad Grants emails in the last 3 days.
- This routine's prompt is out of date (written for the Nov 17 deactivation). The grant has been ACTIVE since Dec 15 and the morning/night checkup task (trig_01B5URwTcKKrJe7EdzgtcMef) is the only one allowed to change Google Ads; it last worked ~10:15 AM ET today. So this run made NO changes and did not open the account. Suggested to Lauren that this old routine be turned off.

## 2026-12-27 night checkup (scheduled run, ~8:45 PM ET)
- **No changes made in Google Ads.**
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-27: 3,785 impressions, 149 clicks, **account CTR 3.94% (rule is 5%)**, 0 conversions, $1,177.88 of grant credit. Since the 10:15 AM changes: +390 impr / +17 clicks (~4.4%). With 4 days left, 5% for December would need ~70 more clicks on ~600 impr (~12%), so **December will end under 5%**; January has to reach 5% to avoid a second month below.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 1,368 / 67 / 4.90%; Daily Water (paused) 688 / 18 / 2.62%; Healthy Desserts 440 / 19 / 4.32%; Gut Health (paused) 262 / 7 / 2.67%; Sugar-Free Desserts 225 / 14 / 6.22%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; No-Bake Desserts 172 / 9 / 5.23%; Reduce Inflammation (paused) 117 / 0; **Gluten-Free Meals (new today) 110 / 5 / 4.55%**; Reduce Stress (paused) 58 / 1; Live Longer Naturally (paused) 56 / 0; Foods to Live Longer (paused) 17 / 0; Raw Vegan Recipes 14 / 2 / 14.3%; Free Healthy Recipes 13 / 0; Fruit Desserts (paused) 12 / 0; Healthy Cereal (paused) 8 / 0; How to Donate a Kidney (paused) 8 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Brand (paused) 2 / 1; Become a Living Donor 2 / 0; all others 0.
- Fast rule: no enabled ad group or ad over ~100 impr is under 4%. Enabled ads over 100: Heart Healthy Foods 1,213 / 60 (4.95%), Healthy Dessert Recipes 427 / 18 (4.22%), No-Bake Dessert Recipes 134 / 8 (5.97%), Desserts Without Sugar 119 / 10 (8.40%), Easy Gluten-Free Meals 110 / 5 (4.55%). **Watch: Healthy Desserts** slid from 4.70% to 4.32% today (+37 impr, 0 clicks); its main ad is 4.22% - pause if it drops under 4%.
- Ads (58 read): none disapproved; old Lydia ad stays Paused (Clickbait). 2-ads gaps (1 enabled ad): **No-Bake Desserts, Gluten-Free Meals, Raw Vegan Recipes, Become a Living Donor** (No-Bake and Gluten-Free are new gaps from this morning's changes). Year-End "Give a Year-End Miracle" ad still has "Kidney" wording in a headline (approved) - flagged again, not changed.
- Sitelinks: 3 account-level, all serving (Success Stories 1,096 / 3.92%, Give a Year-End Gift 1,055 / 4.74%, Become a Living Donor 605 / 5.45%, Eligible (Limited) - health personalized-ads policy, normal). OK.
- Keywords (280 of 314 read): none disapproved; no banned words in enabled keywords; QS 1-2 only [chia pudding recipe] (1/10) and [no sugar desserts] (2/10), already paused. Low search volume (not eligible): the Give in Honor or Memory phrases, "transplant patient charity", "donate to help kidney patients", "charity to donate to before year end", and a few Find/Become a Living Donor phrases.
- Change history: nothing new since this morning (latest Dec 27 7:05 AM MT, Gluten-Free Meals group, already logged).
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2026-12-27 ~9:30 PM ET (Lauren in chat: "Yes, definitely" to adding 2nd ads + simpler reports)
- ADDED a 2nd RSA (15 headlines / 4 descriptions each) to fix the 2-ads gaps. Google: "no policy issues" on all 4.
  - No-Bake Desserts -> /health/no-bake-desserts (path health/no-bake): "Easy No-Bake Desserts / No Oven Needed / No-Bake Pie Crust in Minutes..."
  - Gluten-Free Meals -> /health/easy-gluten-free-meals (path health/gluten-free): "Easy Gluten-Free Meals / Gluten-Free Foods List / Naturally Gluten-Free Foods..." (Google's AI prefill, which included a patient-name headline, was fully replaced.)
  - Raw Vegan Recipes -> /health/raw-vegan-recipes (path health/raw-recipes): "Easy Raw Vegan Recipes / Zucchini Pasta in Minutes / Oil-Free Salad Dressing..."
  - Become a Living Donor -> https://www.saveoneperson.org/become-a-donor (path living-donor/sign-up; the group's other ad goes to the myths-facts page): "How to Become a Living Donor / Sign-Up Is Free / Signing Up Never Commits You..." No "kidney" wording; claims match the sign-up page (free, not a promise, stop any time, 18+).
- Every enabled ad group now has at least 2 enabled ads.
- Scheduled checkup task prompt updated: reports now plain language with a "What you need to do" list at the top.

## 2026-12-28 morning checkup (scheduled run, ~7:45 AM MT / 9:45 AM ET)
- **No changes made in Google Ads.** (Keywords table set to show 500 rows; display only.)
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-28: 3,954 impressions, 154 clicks, **account CTR 3.89% (rule is 5%)**, 0 conversions, $1,199.40 of grant credit. Since last night: +169 impr / +5 clicks (~3.0%, slow overnight). December will end under 5% (would need ~70 more clicks on ~550 impr, ~13%). January has to reach 5%.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 1,450 / 69 / 4.76%; Daily Water (paused) 688 / 18 / 2.62%; Healthy Desserts 462 / 19 / 4.11%; Gut Health (paused) 262 / 7 / 2.67%; Sugar-Free Desserts 231 / 14 / 6.06%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; No-Bake Desserts 179 / 9 / 5.03%; Gluten-Free Meals 160 / 8 / 5.00%; Reduce Inflammation (paused) 117 / 0; Reduce Stress (paused) 58 / 1; Live Longer Naturally (paused) 56 / 0; Foods to Live Longer (paused) 17 / 0; Free Healthy Recipes 15 / 0; Raw Vegan Recipes 14 / 2 / 14.3%; Fruit Desserts (paused) 12 / 0; Healthy Cereal (paused) 8 / 0; How to Donate a Kidney (paused) 8 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Become a Living Donor 2 / 0; all others (Healthy Ice Cream, Patient Stories, Find a Living Donor, Year-End groups, Peptides) 0. Become a Living Kidney Donor campaign 14 impr / 0.
- Fast rule: no enabled ad group or ad over ~100 impr is under 4%. **Edge case: ad "Healthy Dessert Recipes" (Healthy Desserts) 449 / 18 = 4.01%** (0 clicks on +22 impr overnight; group 4.11%). Not paused (still at/above 4%); next run pauses it if it slips under 4% - the group's other ad "Healthy Desserts" (13 / 1) would then carry it, so a new 2nd ad would be needed. Other enabled ads over 100: Heart Healthy Foods 1,270 / 62 (4.88%), No-Bake Dessert Recipes 140 / 8 (5.71%), Easy Gluten-Free Meals 137 / 6 (4.38%), Desserts Without Sugar 120 / 10 (8.33%), 7 Foods for a Healthy Heart 116 / 6 (5.17%).
- Ads: none disapproved; old Lydia ad stays Paused (Clickbait). All 4 ads added last night are Eligible. Every enabled ad group has 2+ enabled ads. Year-End "Give a Year-End Miracle" ads still have "Kidney" wording in a headline (approved) - flagged, not changed.
- Sitelinks: 3 account-level (Success Stories 1,140 / 4.12%, Give a Year-End Gift 1,080 / 4.91%, Become a Living Donor 621 / 5.48%, Eligible (Limited) - health personalized-ads, normal). OK. (Old "Donor Donations" sitelink on paused Branded campaign is Disapproved - destination not working; no effect.)
- Keywords (314, all read): none disapproved; no banned words in enabled keywords; QS 1-2 only [chia pudding recipe] and [no sugar desserts], already paused.
- Change history: nothing new since last night's logged changes (latest Dec 27 7:04 PM MT).
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2026-12-28 ~10:25 AM ET (reactivation-watch scheduled run)
- Gmail: no new Google Ads / Ad Grants emails in the last 3 days (only our own Dec 27 night-check email to Lauren).
- Account 684-224-8625 overview: no deactivation banner (account active; only the generic "Improve account security" banner, not acted on). Dec 1-28: 155 clicks / 3.99K impr (~3.9% CTR), $1.2K.
- Full audit was already done by the morning checkup ~40 min earlier; no changes made this run. Note: this watch task's prompt is outdated (account was reactivated long ago) - Lauren may want to retire it.

## 2026-12-28 night checkup (scheduled run, ~8:45 PM ET)
- **CHANGE: PAUSED ad group "Healthy Desserts"** (Health Tips) under Lauren's fast rule: 536 impr / 21 clicks = **3.92%** (was 4.11% this morning; +74 impr / +2 clicks today). Its main ad "Healthy Dessert Recipes" was 522 / 20 = 3.83%. Pausing the group (not just the ad) avoids leaving a 1-ad group.
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-28: 4,753 impressions, 195 clicks, **account CTR 4.10% (rule is 5%)**, 0 conversions, $1,453.82 of grant credit. Since this morning: +799 impr / +41 clicks (~5.1%) - best day of the month by volume. December still ends under 5% (would need ~160 more clicks in 3 days); January must reach 5%.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 1,787 / 89 / 4.98%; Daily Water (paused) 688 / 18 / 2.62%; Healthy Desserts (PAUSED tonight) 536 / 21 / 3.92%; Gluten-Free Meals 450 / 23 / 5.11%; Sugar-Free Desserts 275 / 17 / 6.18%; Gut Health (paused) 262 / 7 / 2.67%; No-Bake Desserts 210 / 9 / 4.29%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; Reduce Inflammation (paused) 117 / 0; Reduce Stress (paused) 58 / 1; Live Longer Naturally (paused) 56 / 0; Free Healthy Recipes 37 / 1 / 2.70%; Foods to Live Longer (paused) 17 / 0; Raw Vegan Recipes 15 / 2 / 13.3%; Fruit Desserts (paused) 12 / 0; Healthy Cereal (paused) 8 / 0; How to Donate a Kidney (paused) 8 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Become a Living Donor 2 / 0; all others 0. Become a Living Kidney Donor campaign 14 / 0.
- Fast rule, other enabled ads over 100: Heart Healthy Foods 1,498 / 77 (5.14%), 7 Foods for a Healthy Heart 225 / 11 (4.89%), Easy Gluten-Free Meals (Naturally GF) 270 / 11 (**4.07%, edge - watch**), Easy Gluten-Free Meals (Foods List) 180 / 12 (6.67%), No-Bake Dessert Recipes 167 / 8 (4.79%), Desserts Without Sugar 132 / 10 (7.58%). Watch (under 100): Free Healthy Recipes ad "Free Healthy Recipes" 32 / 0. No-Bake group slid to 4.29% (was 5.03%).
- Ads (~63 read): none disapproved; old Lydia ad stays Paused (Clickbait). Every enabled ad group has 2+ enabled ads (Healthy Desserts now paused, so no gap). Year-End "Give a Year-End Miracle" / "Your Gift Tells Their Story" ads still have "Kidney" wording in headlines (approved) - flagged, not changed. Become a Living Donor group shows "Some ads limited by policy" (health personalized-ads, normal).
- Sitelinks: 3 account-level (Success Stories 1,332 / 3.98%, Give a Year-End Gift 1,169 / 4.88%, Become a Living Donor Eligible (Limited) 5.09%). OK.
- Keywords (all 314 read): none disapproved; no banned words in enabled keywords; QS 1-2 only [chia pudding recipe] (1/10) and [no sugar desserts] (2/10), already paused. Low search volume: Give in Honor or Memory phrases, "transplant patient charity", "donate to help kidney patients", "charity to donate to before year end", [how to ask someone for a kidney], "give a kidney to a stranger".
- Change history: nothing new besides tonight's pause (latest before it: Dec 27 7:04 PM MT).
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2026-12-29 morning checkup (scheduled run, ~7:45 AM MT / 9:45 AM ET)
- **No changes made in Google Ads.** (Keywords table set to show 500 rows; display only.)
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-29: 4,946 impressions, 201 clicks, **account CTR 4.06% (rule is 5%)**, 0 conversions, $1,483.16 of grant credit. Since last night: +193 impr / +6 clicks (~3.1%, slow overnight). December will end under 5% (would need ~110 more clicks in 2 days); January must reach 5%.
- **NEW (not made by this checkup, not logged before):** change history shows a **Bulk upload by save1person1@gmail.com at 5:34 AM MT today** that created 4 ad groups in Health Tips, each with 1 RSA and exact/phrase keywords:
  - Healthy Snacks (Eligible): [healthy snack recipes], [easy healthy snacks], [healthy snacks to make], [flax crackers recipe]; ad "Easy Healthy Snacks to Make / Crunchy Snacks, No Chips / Make Your Own Flax Crackers".
  - Healthy Dessert Recipes (Eligible): "healthy dessert recipes" (phrase) - **same keyword that ran in the Healthy Desserts group paused last night at 3.92%** - watch closely.
  - High Fiber Foods (Pending - ad under review): [foods high in fiber], [high fiber foods list], [easy high fiber foods].
  - Healthy Skin Foods (Pending - ad under review): [best foods for skin], [foods for healthy skin], [foods good for skin], [collagen rich foods].
  - No banned words found in these ads/keywords. **2-ads gap: all 4 new groups have only 1 enabled ad.** Not fixed here (unknown who/what made them; may still be in progress) - flagged to Lauren.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 1,885 / 93 / 4.93%; Daily Water (paused) 688 / 18 / 2.62%; Healthy Desserts (paused) 537 / 21 / 3.91%; Gluten-Free Meals 500 / 24 / 4.80%; Sugar-Free Desserts 299 / 17 / 5.69%; Gut Health (paused) 262 / 7 / 2.67%; No-Bake Desserts 225 / 10 / 4.44%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; Reduce Inflammation (paused) 117 / 0; Reduce Stress (paused) 58 / 1; Live Longer Naturally (paused) 56 / 0; Free Healthy Recipes 41 / 1 / 2.44%; Foods to Live Longer (paused) 17 / 0; Raw Vegan Recipes 15 / 2 / 13.3%; Fruit Desserts (paused) 12 / 0; Healthy Cereal (paused) 8 / 0; How to Donate a Kidney (paused) 8 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Become a Living Donor 2 / 0; Healthy Ice Cream 1 / 0; all others 0 (incl. the 4 new groups).
- Fast rule: no enabled ad group or ad over ~100 impr is under 4%. Enabled ads over 100: Heart Healthy Foods 1,572 / 80 (5.09%), 7 Foods for a Healthy Heart 249 / 12 (4.82%), Easy Gluten-Free Meals (Naturally GF) 286 / 12 (**4.20%, watch**), Easy Gluten-Free Meals (Foods List) 215 / 12 (5.58%), No-Bake Dessert Recipes 177 / 9 (5.08%), Desserts Without Sugar 141 / 10 (7.09%). Watch (under 100): Free Healthy Recipes group 41 / 1.
- Ads (72 read): none disapproved. Every older enabled ad group has 2+ enabled ads; gaps only in the 4 new groups (above). Year-End / Kidney Charity Donation ads still have "Living Kidney Donors" / "living kidney donor" wording (approved, 0 impr) - flagged again, not changed.
- Sitelinks: 3 account-level (Success Stories 1,376 / 4.22%, Give a Year-End Gift 1,195 / 4.77%, Become a Living Donor Eligible (Limited)). OK.
- Keywords (all 338 read): none disapproved; no banned words in enabled keywords; QS 1-2 only [chia pudding recipe] and [no sugar desserts], already paused.
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).
- Repo note: `git fetch`/`pull` from origin (abhishek-donekal/save-one-person) hung this run; entry committed on top of local HEAD.

## 2026-12-29 ~10:25 AM ET (reactivation-watch scheduled run)
- Gmail: no new Google Ads / Ad Grants emails in the last 3 days.
- Account 684-224-8625 overview: no deactivation banner (active; only the generic "Improve account security" banner, not acted on). Dec 1-29: 205 clicks / 5.02K impr (~4.1% CTR), $1.52K.
- Full audit done by the morning checkup ~40 min earlier; no changes made this run. This watch task's prompt is outdated (account reactivated long ago) - Lauren may want to retire it.

## 2026-12-29 — weekly growth task: ready-to-build ad group (NOT built)
No Ads changes by this task (Lauren's Nov 27 rule: only the Ads checkup task edits, after her YES; also the target page is not live yet, see growth-log 2026-12-29).
When /blog/justin-lepri-19-needs-a-living-kidney-donor is live, ad group **"Teen Needs a Living Kidney Donor"** (campaign SOP Grant - Living Kidney Donors) -> https://www.saveonepersonnow.org/blog/justin-lepri-19-needs-a-living-kidney-donor
- Phrase keywords (10): "teen needs a kidney donor", "young adult kidney failure", "stage 5 kidney failure", "living kidney donor florida", "kidney donor type o", "kidney donor blood type a", "become a living kidney donor", "kidney donor questionnaire", "how to become a kidney donor", "uf health kidney transplant"
- RSA 1 headlines: Justin, 19, Needs a Kidney | Be a Living Kidney Donor | Blood Type A or O? | Help a Teen Get a Transplant | Free Donor Questionnaire | No Commitment to Start | Read Justin's Story | Save One Person
- RSA 2 headlines: Not a Match? You Can Help | Paired Donation Can Help | Share His Story Today | One Donor Can Change a Life | Living Donor Facts | UF Health Transplant Team | From Graduation to Waitlist | Save One Person
- Descriptions (both): "Justin walked across his graduation stage days after leaving the hospital. Read his story." / "Living kidney donors: 18+, good health. The transplant team does all the testing." / "Filling out the first form doesn't commit you. Learn how living donation works." / "Not a match? Paired kidney donation can still help someone get a transplant."
- All lengths checked (headlines <=30, descriptions <=90). No buy/sell/pay/money wording.

## 2026-12-29 night checkup (scheduled run, ~8:45 PM ET)
- **No changes made in Google Ads by this checkup.**
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-29: 5,499 impressions, 228 clicks, **account CTR 4.15% (rule is 5%)**, 0 conversions, $1,678.63 of grant credit. Since this morning: +553 impr / +27 clicks (~4.9%). December will end around 4.1-4.2% (5% would need ~50+ more clicks than impressions allow in 2 days); January must reach 5%.
- **Changes made today by save1person1@gmail.com in the web client (not by a checkup; logged here as observed):** 9:25 AM MT paused 2 phrase keywords in Gluten-Free Meals; 10:37-10:40 AM edited the RSAs in High Fiber Foods, Healthy Skin Foods, Healthy Snacks, Healthy Dessert Recipes; 11:58 AM **paused ad group High Fiber Foods** (114 impr / 2 clicks = 1.75%); 12:01 PM changed (paused) 1 RSA in Heart Healthy Foods ("7 Foods for a Healthy Heart", 278 / 12 = 4.32%); 12:02 PM bulk upload created 2 new RSAs in Heart Healthy Foods ("Foods for a Healthy Heart" variants). Also paused at some point: "Healthy No-Bake Desserts" ad (38 / 1) and one "Sugar-Free Desserts" ad (69 / 2).
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 2,035 / 99 / 4.86%; Daily Water (paused) 688 / 18 / 2.62%; Gluten-Free Meals 671 / 38 / 5.66%; Healthy Desserts (paused) 537 / 21 / 3.91%; Sugar-Free Desserts 316 / 18 / 5.70%; Gut Health (paused) 262 / 7 / 2.67%; No-Bake Desserts 242 / 12 / 4.96%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; Reduce Inflammation (paused) 117 / 0; High Fiber Foods (paused today) 114 / 2 / 1.75%; Reduce Stress (paused) 58 / 1; Free Healthy Recipes 57 / 1 / 1.75%; Healthy Skin Foods 57 / 1 / 1.75%; Live Longer Naturally (paused) 56 / 0; Foods to Live Longer (paused) 17 / 0; Raw Vegan Recipes 16 / 2 / 12.5%; Fruit Desserts (paused) 12 / 0; Healthy Cereal (paused) 8 / 0; How to Donate a Kidney (paused) 8 / 0; Healthy Dessert Recipes 8 / 1 / 12.5%; Donate a Kidney to a Stranger (paused) 4 / 0; Healthy Ice Cream 2 / 0; Become a Living Donor 2 / 0; Healthy Snacks 1 / 0; all others (Year-End groups, Patient Stories, Find a Living Donor, Peptides) 0.
- Fast rule: no enabled ad group or ad over ~100 impr is under 4%. Enabled ads over 100: Heart Healthy Foods 1,686 / 85 (5.04%), Easy Gluten-Free Meals (Naturally GF) 356 / 15 (**4.21%, watch**), Easy Gluten-Free Meals (Foods List) 315 / 23 (7.30%), No-Bake Dessert Recipes 192 / 11 (5.73%), Desserts Without Sugar 146 / 10 (6.85%). Watch (under 100): Healthy Skin Foods 57 / 1 and Free Healthy Recipes 57 / 1 (its "Free Healthy Recipes" ad 51 / 0).
- Ads (~68 read): none disapproved; old Lydia/Become a Living Donor ad stays Paused (Clickbait). **2-ads gaps (1 enabled ad): Healthy Skin Foods, Healthy Snacks, Healthy Dessert Recipes** (the new Dec 29 groups) - flagged, not fixed. Year-End Tax-Deductible Giving: the all-ads table listed no ads under it, but its own ads page showed the same 2 ads as Kidney Charity Donation ("Give a Year-End Miracle", "Your Gift Tells Their Story") - UI ambiguity, 0 impr, recheck next run. Those 2 ads still have "Living Kidney Donors" / "Kidney Charity" wording (approved) - flagged again, not changed.
- Sitelinks: 3 account-level (Success Stories 1,556 / 4.37%, Give a Year-End Gift 1,304 / 4.60%, Become a Living Donor Eligible (Limited) 4.76%). OK.
- Keywords (326 read, 168 enabled): none disapproved; no banned words in enabled keywords (Peptides group keywords are generic "are peptides safe"-type, no product names); QS 1-2 only [chia pudding recipe] (1/10) and [no sugar desserts] (2/10), already paused. Low search volume: 10 (Give in Honor or Memory phrases, "transplant patient charity", "donate to help kidney patients", "charity to donate to before year end", [how to ask someone for a kidney], "give a kidney to a stranger").
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- Weekly-growth "Teen Needs a Living Kidney Donor" spec above NOT built: it uses kidney-donor wording and a patient name in keywords, which this checkup's rules forbid.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2026-12-30 morning checkup (scheduled run, ~7:45 AM MT / 9:45 AM ET)
- **No changes made in Google Ads.** (Keywords table set to show 500 rows; display only.)
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-30: 5,533 impressions, 232 clicks, **account CTR 4.19% (rule is 5%)**, 0 conversions, $1,721.94 of grant credit. Since last night: +34 impr / +4 clicks (slow overnight). December ends ~4.2% (under 5%); January must reach 5%.
- **Observed (not made by a checkup):** Dec 29 7:29 PM MT bulk upload by save1person1@gmail.com created 3 RSAs in Health Tips - "Healthy Snack Ideas" (Healthy Snacks), "Healthy Desserts to Make" (Healthy Dessert Recipes), "What to Eat for Healthy Skin" (Healthy Skin Foods). This closes last night's 2-ads gaps. Nothing else in change history since.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 2,045 / 100 / 4.89%; Daily Water (paused) 688 / 18 / 2.62%; Gluten-Free Meals 682 / 40 / 5.87%; Healthy Desserts (paused) 537 / 21 / 3.91%; Sugar-Free Desserts 321 / 19 / 5.92%; Gut Health (paused) 262 / 7 / 2.67%; No-Bake Desserts 243 / 12 / 4.94%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; Reduce Inflammation (paused) 117 / 0; High Fiber Foods (paused) 114 / 2 / 1.75%; Healthy Skin Foods 66 / 1 / 1.52%; Reduce Stress (paused) 58 / 1; Free Healthy Recipes 56 / 1 / 1.79%; Live Longer Naturally (paused) 56 / 0; Foods to Live Longer (paused) 17 / 0; Raw Vegan Recipes 16 / 2 / 12.5%; Fruit Desserts (paused) 12 / 0; Healthy Dessert Recipes 9 / 1 / 11.1%; Healthy Cereal (paused) 8 / 0; How to Donate a Kidney (paused) 8 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Healthy Ice Cream 2 / 0; Become a Living Donor 2 / 0; Healthy Snacks 1 / 0; all others (Year-End groups, Patient Stories, Find a Living Donor, Peptides, James Ellsworth) 0. Become a Living Kidney Donor campaign 14 / 0.
- Fast rule: no enabled ad group or ad over ~100 impr is under 4%. Enabled ads over 100: Heart Healthy Foods 1,695 / 85 (5.01%), Easy Gluten-Free Meals (Naturally GF) 360 / 16 (4.44%), Easy Gluten-Free Meals (Foods List) 322 / 24 (7.45%), No-Bake Dessert Recipes 193 / 11 (5.70%), Desserts Without Sugar 146 / 10 (6.85%). **Watch (nearing 100):** Healthy Skin Foods group 66 / 1 (1.52%) and Free Healthy Recipes group 56 / 1 (1.79%; its "Free Healthy Recipes" ad 50 / 0) - pause when they reach ~100 if still under 4%.
- Ads (74 read): none disapproved; old Become a Living Donor ad stays Paused (Clickbait). **Every enabled ad group now has 2+ enabled ads.** Year-End "Give a Year-End Miracle" / "Your Gift Tells Their Story" ads (Kidney Charity Donation + Year-End Tax-Deductible) still have "Living Kidney Donors" / "Kidney Charity" wording (approved, 0 impr) - flagged again, not changed.
- Sitelinks: 3 account-level (Success Stories 1,573 / 4.45%, Give a Year-End Gift 1,311 / 4.65%, Become a Living Donor Eligible (Limited, health personalized-ads) 786 / 4.96%). OK.
- Keywords (all 326 read, 157 eligible): none disapproved; no banned words in enabled keywords; QS 1-2 only [chia pudding recipe] (1/10) and [no sugar desserts] (2/10), already paused. Low search volume: 15.
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).
- Repo note: `git fetch` from origin hung again this run; entry committed on top of local HEAD.

## 2026-12-30 reactivation-watch run (~10:25 AM ET)
- Gmail: no new Google Ads / Ad Grants emails in the last 2 days.
- Account 684-224-8625 overview: no deactivation banner (active; only the generic "Improve account security" banner, not acted on). Dec 1-30: 235 clicks / 5.54K impr (~4.2% CTR), $1.73K.
- Full audit done by the morning checkup ~40 min earlier; no changes made this run. This watch task is outdated (account reactivated long ago) - Lauren may want to retire it.

## 2026-12-31 morning checkup (scheduled run, ~9:05 AM ET)
- Browser: Claude in Chrome was not connected this run; used the built-in browser pane (already signed in to Google Ads, account 684-224-8625).
- **CHANGE: PAUSED ad group "Healthy Skin Foods"** (Health Tips) under Lauren's fast rule: 129 impr / 3 clicks = **2.33%** (was 66 / 1 yesterday morning). Its ads: "Foods for Healthy Skin" 117 / 2 (1.71%), "What to Eat for Healthy Skin" 12 / 1. Pausing the group (not one ad) avoids leaving a 1-ad group.
- Budget: $329/day total (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand paused). OK.
- Dec 1-31 (today partial): 5,902 impressions, 256 clicks, **account CTR 4.34% (rule is 5%)**, 0 conversions, $1,832.71 of grant credit. Since Dec 30 morning: +369 impr / +24 clicks (~6.5%). December ends ~4.3-4.4% (first month under 5%); January must reach 5% to avoid deactivation.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 2,164 / 112 / 5.18%; Gluten-Free Meals 797 / 47 / 5.90%; Daily Water (paused) 688 / 18 / 2.62%; Healthy Desserts (paused) 537 / 21 / 3.91%; Sugar-Free Desserts 346 / 19 / 5.49%; Gut Health (paused) 262 / 7 / 2.67%; No-Bake Desserts 253 / 13 / 5.14%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; Healthy Skin Foods (PAUSED today) 129 / 3 / 2.33%; Reduce Inflammation (paused) 117 / 0; High Fiber Foods (paused) 114 / 2 / 1.75%; Free Healthy Recipes 66 / 2 / 3.03%; Reduce Stress (paused) 58 / 1; Live Longer Naturally (paused) 56 / 0; Healthy Dessert Recipes 32 / 2 / 6.25%; Foods to Live Longer (paused) 17 / 0; Raw Vegan Recipes 17 / 2 / 11.8%; Fruit Desserts (paused) 12 / 0; Healthy Cereal (paused) 8 / 0; How to Donate a Kidney (paused) 8 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Healthy Ice Cream 2 / 0; Healthy Snacks 2 / 0; Become a Living Donor 2 / 0; all others (James Ellsworth paused; Donate to Charity, Give in Honor or Memory, Kidney Charity Donation, Year-End Tax-Deductible, Patient Stories, Find a Living Donor, Peptides) 0. Brand campaign 2 / 1.
- Fast rule, enabled ads over 100: Heart Healthy Foods 1,802 / 96 (5.33%), Easy Gluten-Free Meals (Foods List) 403 / 28 (6.95%), Easy Gluten-Free Meals (Naturally GF) 394 / 19 (4.82%), No-Bake Dessert Recipes 202 / 12 (5.94%), Desserts Without Sugar 150 / 10 (6.67%). All OK. **Watch (under 100):** Free Healthy Recipes group 66 / 2 (3.03%; its "Free Healthy Recipes" ad 58 / 1) - pause at ~100 if still under 4%. Sugar-Free "Craving Something Sweet?" ad 66 / 2 (3.03%).
- Ads (73 read): none disapproved; old Become a Living Donor ad stays Paused (Clickbait). Every enabled ad group has 2+ enabled ads. Year-End Tax-Deductible Giving again lists no ads in the all-ads table (same UI ambiguity as Dec 29; 0 impr). Kidney Charity Donation ads still have "Living Kidney Donors" / "Kidney Charity" wording (approved, 0 impr) - flagged again, not changed.
- Sitelinks: 3 account-level (Success Stories 1,686 / 4.69%, Give a Year-End Gift 1,383 / 4.84%, Become a Living Donor Eligible (Limited, health personalized-ads) 830 / 5.54%). OK. Old campaign-level "Donor Donations"/"Donor Needed" disapproved (destination not working) on paused campaign - no effect.
- Keywords (all 326 read, 165 live): none disapproved; no banned words or patient names in live keywords; QS 1-2 only [chia pudding recipe] (1/10) and [no sugar desserts] (2/10), already paused. Low search volume: 11.
- Change history: nothing new since Dec 29 7:29 PM MT bulk upload (today's pause not yet listed at read time).
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt.

## 2026-12-31 night checkup (scheduled run, ~8:45 PM ET / 6:45 PM MT)
- Browser: Claude in Chrome not connected; used the built-in browser pane (signed in, account 684-224-8625).
- **No changes made in Google Ads by this checkup.** (Keywords table set to show 500 rows; display only.)
- Budget: account total $329/day (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand $9 paused). OK.
- Dec 1-31 (reporting through ~6:45 PM MT): 6,194 impressions, 270 clicks, **account CTR 4.36% (rule is 5%)**, 0 conversions, $1,904.52 of grant credit. Since this morning: +292 impr / +14 clicks (~4.8%). **December closes under 5% (first month below).** January must reach 5% or the account risks deactivation after a 2nd month.
- **Observed (not made by a checkup), change history:** Dec 31 7:35 AM MT bulk upload by save1person1@gmail.com created ad group **"Healthy New Year's Party Food"** (Health Tips) with 2 RSAs ("Healthy New Year's Eve Snacks", "Healthy New Year's Party Food"; both Eligible) and 8 exact keywords ([healthy party snacks], [healthy party food], [healthy party appetizers], [healthy new years eve food/appetizers/recipes/snacks/party food]); 0 impr so far. Dec 31 6:19-6:20 PM MT web client (manual): **paused ad groups Sugar-Free Desserts (381 / 19 = 4.99%) and No-Bake Desserts (272 / 13 = 4.78%)** and 1 phrase keyword in Heart Healthy Foods ("heart healthy foods", 34 clicks, 4.59%). Both groups were above the 4% fast-rule line; paused by the account owner.
- Per ad group (impr / clicks / CTR): Heart Healthy Foods 2,271 / 118 / 5.20%; Gluten-Free Meals 884 / 53 / 6.00%; Daily Water (paused) 688 / 18 / 2.62%; Healthy Desserts (paused) 537 / 21 / 3.91%; Sugar-Free Desserts (paused today) 381 / 19 / 4.99%; No-Bake Desserts (paused today) 272 / 13 / 4.78%; Gut Health (paused) 262 / 7 / 2.67%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; Healthy Skin Foods (paused) 131 / 3 / 2.29%; Reduce Inflammation (paused) 117 / 0; High Fiber Foods (paused) 114 / 2 / 1.75%; Free Healthy Recipes 73 / 2 / 2.74%; Healthy Dessert Recipes 63 / 4 / 6.35%; Reduce Stress (paused) 58 / 1; Live Longer Naturally (paused) 56 / 0; Raw Vegan Recipes 25 / 2 / 8.00%; Foods to Live Longer (paused) 17 / 0; Fruit Desserts (paused) 12 / 0; Healthy Cereal (paused) 8 / 0; How to Donate a Kidney (paused) 8 / 0; Donate a Kidney to a Stranger (paused) 4 / 0; Healthy Snacks 3 / 0; Healthy Ice Cream 2 / 0; Become a Living Donor 2 / 0; all others 0 (James Ellsworth paused; Donate to Charity, Give in Honor or Memory, Kidney Charity Donation, Year-End Tax-Deductible, Healthy New Year's Party Food, Patient Stories, Find a Living Donor, Peptides). Brand campaign 2 / 1.
- Fast rule, enabled ads over 100: Heart Healthy Foods 1,900 / 101 (5.32%), Easy Gluten-Free Meals (Foods List) 462 / 34 (7.36%), Easy Gluten-Free Meals (Naturally GF) 422 / 19 (4.50%). All OK. **Watch (under 100):** Free Healthy Recipes group 73 / 2 (2.74%; its "Free Healthy Recipes" ad 63 / 1) - pause at ~100 if still under 4%.
- Ads (71 of 76 read): none disapproved; old Become a Living Donor ad stays Paused (Clickbait). Every enabled ad group has 2+ enabled ads (Year-End Tax-Deductible again not listed in all-ads table - same UI ambiguity as before; 0 impr). Kidney Charity Donation ads still have "Living Kidney Donors" / "Kidney Charity" wording (approved, 0 impr) - flagged again, not changed. Become a Living Donor ad headline "Can You Live With One Kidney?" noted (Eligible).
- Sitelinks: 3 account-level (Success Stories 1,780 / 4.72%, Give a Year-End Gift 1,432 / 5.17%, Become a Living Donor Eligible (Limited, health personalized-ads)). OK. Old campaign-level disapproved sitelinks sit on paused/old campaigns - no effect.
- Keywords (all 334 read, 150 not paused): none disapproved; no banned words or patient names in live keywords; QS 1-2 only [chia pudding recipe] (1/10) and [no sugar desserts] (2/10), already paused (and their groups now paused). Low search volume: 16.
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- Note for Lauren: the New Year's Party Food group's keywords are New Year's Eve specific; suggest pausing it after Jan 1. With Sugar-Free and No-Bake paused, nearly all traffic now comes from Heart Healthy Foods and Gluten-Free Meals.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2027-01-01 morning checkup (scheduled run, ~7:50 AM MT / 9:50 AM ET)
- Browser: Claude in Chrome not connected; used the built-in browser pane (signed in, account 684-224-8625).
- **No changes made in Google Ads by this checkup.** (Keywords table set to show 500 rows; display only.)
- Budget: account total $329/day (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand $9 paused). OK.
- **December final (account):** 6,245 impressions, 271 clicks, **CTR 4.34% (rule is 5%)**, $1,910.21 grant credit (ad groups total 6,243 / 270 / 4.32%, $1,903.43; Brand 2 / 1). **December closed under 5% - first month below. January must reach 5%** or the account risks deactivation.
- **January MTD (Jan 1, early):** 2 impressions, 1 click (Heart Healthy Foods 1 / 1; Healthy Dessert Recipes 1 / 0). Too early to judge.
- **Observed (not by a checkup):** ad group "Healthy New Year's Party Food" is now Paused (was enabled at last night's check; paused after it, not listed in Jan 1 change history, so done Dec 31 evening). Matches last night's suggestion.
- Enabled ad groups (15): Heart Healthy Foods, Gluten-Free Meals, Free Healthy Recipes, Healthy Dessert Recipes, Raw Vegan Recipes, Healthy Ice Cream, Healthy Snacks, Peptides (Health Tips); Become a Living Donor, Patient Stories, Find a Living Donor (Become a Living Kidney Donor); Donate to Charity, Give in Honor or Memory, Kidney Charity Donation, Year-End Tax-Deductible Giving (Year-End Giving).
- December per ad group (impr / clicks / CTR): Heart Healthy Foods 2,280 / 119 / 5.22%; Gluten-Free Meals 911 / 53 / 5.82%; Daily Water (paused) 688 / 18 / 2.62%; Healthy Desserts (paused) 537 / 21 / 3.91%; Sugar-Free Desserts (paused) 381 / 19 / 4.99%; No-Bake Desserts (paused) 272 / 13 / 4.78%; Gut Health (paused) 262 / 7 / 2.67%; Healthy Smoothie Recipes (paused) 209 / 6 / 2.87%; Healthy Skin Foods (paused) 131 / 3 / 2.29%; Reduce Inflammation (paused) 117 / 0; High Fiber Foods (paused) 114 / 2 / 1.75%; Free Healthy Recipes 73 / 2 / 2.74%; Healthy Dessert Recipes 71 / 4 / 5.63%; Reduce Stress (paused) 58 / 1; rest small or 0.
- Fast rule: no enabled ad group or ad at ~100+ impr under 4% (January counts restarted; nothing over 100 yet). **Watch:** Free Healthy Recipes (73 / 2 = 2.74% in Dec, 0 in Jan) - pause when it passes ~100 combined if still under 4%.
- Ads (73 read): none disapproved; old Become a Living Donor ad stays Paused (Policy: Clickbait). Every enabled ad group has 2+ enabled ads (Year-End Tax-Deductible Giving again not listed in the all-ads table - same UI ambiguity as before; 0 impr).
- **Flag: Year-End Giving ads are now out of date** - "Give before Dec 31" (Kidney Charity Donation "Give a Year-End Miracle"; Donate to Charity "Donate to a Lifesaving Charity" says "Give before December 31"), plus "Year-End Giving That Saves" / "Year-End Tax-Deductible" wording and the account sitelink "Give a Year-End Gift". Campaign still enabled at $79/day. Not changed (not one of the checkup rules) - Lauren to decide: reword for January or pause and move the $79 to Health Tips.
- Kidney Charity Donation ads still have "Living Kidney Donors" / "Kidney Charity" wording (approved, 0 impr) - flagged again, not changed.
- Sitelinks: 3 account-level (Success Stories, Give a Year-End Gift, Become a Living Donor - Eligible (Limited, health in personalized ads)). OK.
- Keywords (all 334 read, 126 live): none disapproved; no banned words or patient names in live keywords; QS 1-2 only [chia pudding recipe] (1/10) and [no sugar desserts] (2/10), already paused. Low search volume: 11.
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2027-01-01 night checkup (scheduled run, ~6:50 PM MT / 8:50 PM ET)
- Browser: Claude in Chrome not connected; used the built-in browser pane (signed in, account 684-224-8625).
- **No changes made in Google Ads by this checkup.**
- Budget: account total $329/day (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand $9 paused). OK.
- **January MTD (Jan 1, through ~6:50 PM MT):** ad groups 271 impressions / 22 clicks / **CTR 8.12%** (campaign view 249 / 22 / 8.84%; reporting lag), $141.30 grant credit, 0 conversions. Above the 5% goal on day 1.
- Per ad group (Jan 1): Gluten-Free Meals 119 / 8 / 6.72%; Heart Healthy Foods 90 / 8 / 8.89%; Healthy Dessert Recipes 41 / 4 / 9.76%; Raw Vegan Recipes 13 / 2 / 15.4%; Free Healthy Recipes 8 / 0; all others 0.
- **Observed (not by a checkup):** Jan 1 1:42 PM MT bulk upload by save1person1@gmail.com. Year-End Giving ad groups Donate to Charity, Kidney Charity Donation and Year-End Tax-Deductible Giving are now Paused (this morning's flag about "Give before Dec 31" wording). Only "Give in Honor or Memory" is still enabled in Year-End Giving (0 impr); campaign budget still $79/day. Account sitelink "Give a Year-End Gift" still live (Eligible, 50 impr / 5 clicks in Jan).
- Enabled ad groups (12): Heart Healthy Foods, Gluten-Free Meals, Free Healthy Recipes, Healthy Dessert Recipes, Raw Vegan Recipes, Healthy Ice Cream, Healthy Snacks, Peptides (Health Tips); Become a Living Donor, Patient Stories, Find a Living Donor (Become a Living Kidney Donor); Give in Honor or Memory (Year-End Giving).
- Fast rule: nothing at ~100+ impr under 4%. Gluten-Free Meals group 119 / 6.72% OK; top ads Heart Healthy Foods 86 / 8, Easy Gluten-Free Meals (Foods List) 70 / 7, second Gluten-Free ad 49 / 1 (2.04%, watch). **Watch:** Free Healthy Recipes (Dec 73 / 2 + Jan 8 / 0 = 81 / 2, 2.5%) - pause at ~100 if still under 4%.
- Ads (71 of 76 read): none disapproved; old Become a Living Donor ad stays Paused (Policy: Clickbait). Every enabled ad group has 2+ enabled ads (Patient Stories 3, Healthy Ice Cream 3, Find a Living Donor 2, Become a Living Donor 2, Give in Honor or Memory 2 + 1 paused).
- Sitelinks: 3 account-level (Success Stories 104 / 7.69%, Give a Year-End Gift 50 / 10.0%, Become a Living Donor 33 / 6.06% Eligible (Limited, health in personalized ads)). OK.
- Keywords (all 334 read, 95 Eligible): none disapproved; no banned words, patient names, or product names in eligible keywords (James Ellsworth keywords only in the paused group); QS 1-2 only [chia pudding recipe] and [no sugar desserts], already paused. Low search volume: 16.
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt; only the generic "Improve account security" banner (not acted on).

## 2027-01-02 morning checkup (scheduled run, ~5:50 AM MT / 7:50 AM ET)
- Browser: built-in browser pane (signed in, account 684-224-8625).
- **No changes made in Google Ads by this checkup.** (Keywords table set to show 500 rows; display only.)
- Budget: account total $329/day (Health Tips $150, Become a Living Kidney Donor $100, Year-End Giving $79; Brand $9 paused). OK.
- **January MTD (Jan 1-2, early Jan 2):** 372 impressions / 24 clicks / **CTR 6.45%** (goal 5%), $153.92 grant credit, 0 conversions. Jan 2 so far: 27 / 1.
- Per ad group (Jan MTD): Gluten-Free Meals 172 / 9 / 5.23%; Heart Healthy Foods 125 / 8 / 6.40%; Healthy Dessert Recipes 53 / 5 / 9.43%; Raw Vegan Recipes 13 / 2 / 15.4%; Free Healthy Recipes 8 / 0; Healthy Snacks 1 / 0; all others 0.
- Fast rule: ad groups over 100 (Gluten-Free 5.23%, Heart Healthy 6.40%) OK. Ads over 100: Heart Healthy Foods 117 / 8 (6.84%), Easy Gluten-Free Meals (Foods List) 102 / 8 (7.84%) OK. **Watch:** Easy Gluten-Free Meals (Naturally Gluten-Free Foods) ad 70 / 1 (1.43%) - at ~100 under 4% it must be paused, but Gluten-Free Meals has only 2 enabled ads, so a replacement ad is needed first (or pause the group). Free Healthy Recipes (Dec 73 / 2 + Jan 8 / 0 = 81 / 2, 2.5%) still under 100.
- Ads (all 76 read): none disapproved; old Become a Living Donor ad stays Paused (Policy: Clickbait). Every enabled ad group has 2+ enabled ads (Heart Healthy 3, Gluten-Free 2, Healthy Dessert Recipes 2, Raw Vegan 2, Free Healthy Recipes 2, Healthy Snacks 2, Healthy Ice Cream 3, Peptides 2, Become a Living Donor 2, Patient Stories 3, Find a Living Donor 2, Give in Honor or Memory 2).
- Sitelinks: 3 account-level, Jan MTD: Success Stories 132 / 9 (6.82%), Give a Year-End Gift 67 / 6 (8.96%), Become a Living Donor 46 / 3 (Eligible (Limited), health in personalized ads). OK. "Give a Year-End Gift" wording is now out of date - flagged again for Lauren.
- Keywords (all 334 read, 95 Eligible, 16 low search volume): none disapproved; no banned words, patient names, or product names in eligible keywords (Peptides keywords are generic safety questions); QS 1-2 only [chia pudding recipe] and [no sugar desserts], already paused.
- Old ad groups (James Ellsworth, How to Donate a Kidney, Donate a Kidney to a Stranger) still paused.
- No "Confirm it's you" prompt.

## 2027-01-02 reactivation-watch run (~10:25 AM ET)
- Gmail: found Rajani's Dec 31 5:47 AM ET reply (case 4-0316000041441, thread 1a21459e9e899206, msg 1a2cbb5e6e7f4a0d), not logged before. It is a generic best-practices template (conversion tracking, specific keywords, negatives, Quality Score 6+, sitelinks/callouts; "begin with Maximize clicks", switch to Maximize conversions after ~15-30 conversions in 30 days). It does NOT answer our Dec 21 / Dec 23 questions about which living-donor keywords are allowed or the Clickbait ad. No request or action from Google. Told Lauren.
- Account 684-224-8625 overview (built-in browser): active, no deactivation banner. Jan 1-2: 391 impr / 31 clicks / CTR 7.93%, $188.
- No changes made in Google Ads this run (full audit done by this morning's checkup). CHIEF_OF_STAFF.md already has no "skip Google Ads" line. This watch task is outdated - Lauren may want to retire it.
