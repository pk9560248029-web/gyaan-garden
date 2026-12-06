CHRISTMAS ACTIVITY PACK (Gyaan Garden | Age 2 Years) – current: v2, 6 Dec 2026

CURRENT FILES (v2 – QC done, waiting for test print + Pankaj approval; see QC_Report_Christmas_Pack_v2.md)
Final_PDFs/  – only the current version is kept here
  gg-christmas-activity-pack-age2-a4-v2.pdf      22 pages, A4 portrait
  gg-christmas-activity-pack-age2-letter-v2.pdf  22 pages, US Letter portrait
  gg-christmas-activity-pack-v2.zip              both PDFs, for store delivery
QC report: QC_Report_Christmas_Pack_v2.md (Master QC, 251 checks) · v1 audit: Audit_Report_Christmas_Pack_v1.md
Free sample: 03_Products/Freebies/Christmas_Pack_Sample/ (v2, 7 pages, FREE SAMPLE corner ribbon:
  cover, welcome + "in the full pack", Trace the Star, Colour the Tree, Dot the Balls, Count the Gifts, terms)

PAGE ORDER (one objective per page)
 1 Cover · 2 Welcome & Contents
 Trace:        3 Gift Box · 4 Candy Canes · 5 Star · 6 Christmas Tree · 7 Take the Gifts to the Tree
 Colour:       8 Christmas Tree · 9 Jingle Bell · 10 Snowman · 11 Christmas Sock
 Dot:          12 Dot the Balls on the Tree · 13 Dot Around the Star
 Count 1-2-3:  14 Count the Gifts · 15 Colour the Christmas Balls
 Look & Match: 16 Big and Small · 17 Match the Same
 Cut & Paste:  18 Put the Star on the Tree · 19 Dress the Snowman
 Bonus:        20 My Christmas Certificate · 21 Make a Christmas Card (cut, fold)
 22 Thank you + Terms

SOURCE
Source/build_christmas.py – reuses the Line_Tracing build (Age_2/Line_Tracing/Source: build.py, build_chapters.py,
fonts_static/) and the Garden Friends illustrations. New Christmas illustrations:
03_Products/Illustrations/garden_friends_christmas.py (+ SVGs gg-xmas-tree, gg-gift, gg-candy-cane, gg-bell,
gg-snowman, gg-snowman-plain, gg-top-hat, gg-scarf, gg-stocking, gg-bauble, gg-snowflake in colour/ and outline/).

Rebuild:  python Source/build_christmas.py <out_dir> --size both --name gg-christmas-activity-pack-age2
          (add --free for the sample; --pages 3,5 for a quick preview)
Needs: google-chrome, pypdf.
Design: master instruction palette (Deep Green #2F5D3A, Mustard #D9A441 accents only, Cream #F5EFE0), Baloo 2 + Nunito.

VERSION HISTORY
v1 (5 Dec 2026): first release, 3 QC rounds (see audit report) – APPROVED by Pankaj on 5 Dec 2026.
v2 (6 Dec 2026): Pankaj found colour outside the outline on p19. Offset colour layer removed from all
    illustrations, snowman hat sage; 300 dpi QC fixed p18 ball loop vs cut circle, p19 hat leaves vs cut box,
    Letter cover footer too close to the edge. v1 files in 99_Archive/Christmas_Pack_Final_PDFs_v1_2026-12-06/.

MARKETING
Listing images: 02_Marketing/Etsy/Christmas_Pack/ (7 PNG, 2000 px) · 02_Marketing/Website/Christmas_Pack/ (WebP/JPG, 1200 px)
Listing text: 02_Marketing/Website/Christmas_Pack/Listing_Text.md (Instamojo, incl. SEO) · 02_Marketing/Etsy/Christmas_Pack/Listing_Text.md
Free sample zip (for an Instamojo free product): 03_Products/Freebies/Christmas_Pack_Sample/gg-christmas-activity-pack-free-sample-v2.zip
