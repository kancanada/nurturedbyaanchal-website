# Kindergarten registration hub: January refresh list

Made Dec 22, 2026. These districts had not posted all their 2027-28 kindergarten dates when we checked.
Most post them in January. Re-read each district's page, update its entry in `_tools/kindergarten_districts.json`
(dates with `school_year: "2027-28"`, `status`, `checked`), then `python3 _tools/build.py`, `python3 _tools/check_site.py`, push.
Never add a date the district's own page doesn't give. Keep last year's dates only until the new ones are posted.

| District | Status on Dec 22, 2026 | Page to check |
|---|---|---|
| SD10 Arrow Lakes | none | https://nes.sd10.bc.ca/registration/ |
| SD49 Central Coast | none | https://sd49.bc.ca/student-programs |
| SD50 Haida Gwaii | none | https://sd50.bc.ca/early-learning/ |
| SD51 Boundary | none | https://www.sd51.bc.ca/our-district/registrations/ |
| SD58 Nicola-Similkameen | none | https://www.nssd.ca/registration |
| SD59 Peace River South | none | https://www.sd59.bc.ca/family/kindergarten-registration |
| SD69 Qualicum | none | https://www.qsdlearns.ca/ |
| SD74 Gold Trail | none | https://www.as.sd74.bc.ca/apps/pages/index.jsp?uREC_ID=1168487&type=d&pREC_ID=1397254 |
| SD78 Fraser-Cascade | none | https://sd78.bc.ca/parents-students/ |
| SD84 Vancouver Island West | none | https://sd84.bc.ca/parent-student-portal/student-forms-sd84/ |
| SD85 Vancouver Island North | none | https://www.sd85.bc.ca/wordpress/supplies-registration/ |
| SD87 Stikine | none | https://www.sd87.bc.ca/parent-and-guardian-resources |
| SD92 Nisga'a | none | https://www.nisgaa.bc.ca/about |
| SD93 Conseil scolaire francophone (CSF) | none | https://www.csf.bc.ca/en/inscription/ |
| SD5 Southeast Kootenay | last year | https://www.sd5.bc.ca/kindergarten-registration |
| SD20 Kootenay-Columbia | last year | https://www.sd20.bc.ca/apps/pages/index.jsp?uREC_ID=1170635&type=d&pREC_ID=1392542 |
| SD28 Quesnel | last year | https://www.sd28.bc.ca/registration |
| SD52 Prince Rupert | last year | https://rupertschools.ca/student-registration-2/ |
| SD60 Peace River North | last year | https://www.prn.bc.ca/register-for-school/ |
| SD64 Gulf Islands | last year | https://www.sd64.bc.ca/student-registration |
| SD70 Pacific Rim | last year | https://www.sd70.bc.ca/page/198/registration |
| SD75 Mission | last year | https://www.mpsd.ca/Schools/K-reg |
| SD81 Fort Nelson | last year | https://sd81.bc.ca/our-district/student-registration/ |
| SD82 Coast Mountains | last year | https://cmsd.bc.ca/registration-and-cross-boundary-applications |
| SD91 Nechako Lakes | last year | https://www.sd91.bc.ca/c3f23417-936a-4954-bbd9-be36a3424ec7 |
| SD22 Vernon | partial | https://www.sd22.bc.ca/student-registration-transfers |
| SD41 Burnaby | partial | https://burnabyschools.ca/kindergarten-registration/ |
| SD54 Bulkley Valley | partial | https://mme.sd54.bc.ca/kindergarten/ |
| SD68 Nanaimo Ladysmith | partial | https://www.sd68.bc.ca/registration-information/ |

Also re-check the posted districts once in mid-January, because districts sometimes move dates.
Hand checks: SD69 Qualicum (site now qsdlearns.ca blocks automated reading) and SD75 Mission (new website).

Pages with under 150 words of district facts are noindexed automatically (`THIN_WORDS`); add facts and rebuild to bring them back (Qualicum, Dec 22, 2026).
