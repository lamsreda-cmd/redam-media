# REDAM — automatic stories (Facebook + Instagram)

Brand: Redam Travel Agency (Metricool brand id `7671028`, timezone Africa/Casablanca).
WhatsApp 060 905 06 21 · www.redamtravel.com · Contact@redamtravel.com

## Rhythm — since 2 Dec 2026: max 4 stories per day (+ Friday), chosen for INTERACTION
(Owner request 29 Nov 2026: ~67 FB stories/week got 0 views; stories were ~4% of IG views. Quality over quantity.)
facebook + instagram, type STORY, no text, Africa/Casablanca:
- **10:00 OFFER** image `stories/out/s_*.jpg` with a reply CTA on the image ("صيفط لينا «بغيت» فالميساج") — only offers still valid (date limits below). Offer CTA set via `cta` in `stories/tool/stories.json`.
- **12:30 ENGAGEMENT** question/choice story `stories/out/e_MMDD.jpg` (kind `engagement` in `stories/tool/daily.json`: icon, q, optional sub, optional options[], cta). One clear question that invites a reply.
- **18:00 REAL client trip video** `stories/clients_cta/<name>_cta.mp4` = client clip from `clients/stories/` (use the `_nr` crop when one exists — owner cropped out) + 2.5 s end card "عجباتك الأجواء؟ جاوبنا على الستوري / واتساب 060 905 06 21" (made by `stories/tool/make_client_cta.py <clip>...`). Do not use VID-20200817-WA0016 (swimwear), VID-20200817-WA0015 and VID_20190713_153009 (man in frame may be the owner — confirm first).
- **21:00 FUN** POV / Story Time `stories/out/f_MMDD.jpg` (kind `fun`), relatable group-trip humour with "تاغي صاحبك / صيفطها لصاحبك" CTA. Never presented as a real customer's story/testimonial.
- **Fridays 09:00** جمعة مباركة `stories/out/j_1..j_4.jpg` (rotation: 27 Nov j_1, 4 Dec j_2, 11 Dec j_3, 18 Dec j_4, 25 Dec j_1, …) — the only 5th story.
- Retired: 08:30 history (h_*), 15:00 motion (m_*), 20:00 fun, and the 11:15/13:45/16:30/22:15 client photo slots. Leave already-scheduled ones; do not create new ones.
- Render: `python3 stories/tool/make_daily.py [ids…]` (only the given ids when ids are passed).
- Never put the same offer twice on the same day; do not repeat an asset within 4 days (questions within 7 days).
- Media URLs are public raw GitHub links:
  `https://raw.githubusercontent.com/lamsreda-cmd/redam-media/main/<path>`

## Schedule log
- 2–8 Dec 2026: scheduled; Instagram published, **every Facebook story failed** ("Error getting Page Access Token", since 1 Dec → the owner must reconnect Facebook in Metricool).
- 9–15 Dec 2026: nothing was scheduled (gap).
- 16–22 Dec 2026 (offer / client video / Friday; engagement = e_MMDD, fun = f_MMDD):
  16 s_omra_11999 / VID-20191119-WA0047_nr · 17 s_ouzoud / VID_54511018_052139_010 · 18 s_dakhla / VID-20200824-WA0017_nr + j_4 ·
  19 s_omra_chaaban / VID-20210529-WA0011_nr · 20 s_grand_sud / VID_20191109_125919_nr · 21 s_merzouga_ouarzazat / VID-20200809-WA0091 ·
  22 s_marrakech / VID_20190908_173436_nr. Next week: start with s_omra_ramadan; s_omra_11999 is expired.

## Engagement stories (`stories/out/`)
q_mz_or_dakhla, t_why_us, q_omra_ana, t_sahara_bag, q_jmel, t_weekend, q_tag_friend, q_istanbul_tunis,
q_budget, t_bivouac, q_memory, t_teambuilding2, q_when, t_omra15, q_destination (s_q_destination), q_teambuilding (s_q_teambuilding)

## Motion offer videos (`stories/motion/`)
m_dakhla, m_ouzoud, m_grand_sud, m_omra_11999, m_marrakech, m_merzouga_ouarzazat, m_omra_ramadan, m_qods,
m_omra_istanbul, m_omra_chaaban, m_nos_offres, m_services, m_site, m_reservez (same date limits as their s_ image)

## Image stories (`stories/out/*.jpg`, made by `stories/tool/make_stories.py` from `stories/tool/stories.json`)
s_merzouga_ouarzazat, s_omra_11999, s_q_destination, s_dakhla, s_omra_istanbul, s_marrakech,
s_qods, s_ouzoud, s_omra_chaaban, s_grand_sud, s_q_teambuilding, s_omra_ramadan, s_services,
s_site, s_nos_offres, s_reservez

Date-bound offers — do NOT schedule after these dates (or edit the sub-line first):
- s_omra_11999: departures 10/11, 24/11, 22/12/2026 → drop after 2026-12-20 (sub-line now shows only 22/12)
- s_omra_istanbul: next departure 04/12/2026 → drop after 2026-12-01
- s_qods: next departure 25/11/2026 → drop after 2026-11-22
- s_omra_chaaban: trip 17/01/2027 → drop after 2027-01-10

## Video stories (≤ 60 s, vertical)
tiktok/01_ra2y_mo3tamirin_matar.mp4, tiktok/02_ra2y_mo3tamirin_makka.mp4, tiktok/03_ra2y_mosafirin_1.mp4,
tiktok/04_ra2y_mosafirin_2.mp4, tiktok/05_ra2y_mosafira_3.mp4, tiktok/06_3ard_dakhla.mp4,
tiktok/07_3ard_imlil_agafay.mp4, tiktok/08_3ard_merzouga.mp4,
tiktok/09_wach_3arf_nasa2ih.mp4 (AI presenter → instagramData.isAiGenerated = true),
videos/redam_istanbul_ugc_v3.mp4, videos/redam_tunisie_ugc_v4.mp4, videos/redam_toutes_nos_offres_v4.mp4
Any new vertical video ≤ 60 s added under `videos/` joins the rotation.

## Rules
- Rotate so the same item is not repeated within 7 days; alternate offers / testimonials / questions.
- Never invent prices, dates or seat counts. Only use what is in the files.
- Never write "الكار" — write "نقل سياحي مكيّف".
- The first batch covers 2026-10-29 → 2026-11-11.

## Client stories (from Drive "Redam Client photos videos")
- 11:15 / 13:45 / 16:30 / 22:15 daily, Nov 14 - Dec 2 (75 stories: 63 photos + 11 video highlights), files in clients/stories/.
- Skipped VID-20200817-WA0016 (swimwear) pending user answer. 4 photos with the user in shorts held back for outfit fix.
