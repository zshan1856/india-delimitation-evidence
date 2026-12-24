# Release checklist (for the maintainer)

Nothing here is done by the assistant: each step changes who can see the project.

1. **Borders.** (25 Dec: caution notice added on the Jammu and Kashmir and Arunachal pages; decided by the maintainer.) The seat outlines are redrawn from open data; their depiction of India's external boundary (Jammu and Kashmir, Ladakh, Arunachal Pradesh) has not been checked against the official depiction (GOVERNANCE rule 6). Either get that checked, or keep national maps out of the public page (state pages only) until it is. This is a legal point, not ours to settle.
2. **Licences still unconfirmed.** TCPD (electors, results; 25 Dec: maintainer has emailed tcpd-contact, no reply yet): the Lok Dhaba site says "free and open" and asks for citation of the Trivedi Centre but names no licence; ask tcpd-contact@ashoka.edu.in, or keep only small factual extracts as now. Pre-2008 map (Sukhtankar and Patnam): research use with credit; we do not redistribute; ask the authors before showing old outlines. Assam outline mirror: unlicensed, see the Assam repo notes.
3. **Reviewers.** Send `docs/FOR_REVIEWERS.md` to one or two people (a statistician or demographer, someone who knows delimitation). The page ships as an unreviewed draft either way (GOVERNANCE rule 5).
4. **Pages.** Repository Settings, Pages, deploy from branch `main`, folder `/ (root)`: the root `index.html` redirects to `site/`. Check the live page on a phone. The Assam explorer link points to its own Pages site, which must be on too.
5. **Tag.** `git tag v0.1.0 && git push origin v0.1.0`; update `CITATION.cff` (`version`, `date-released`) first. Release notes: copy from CHANGELOG.md. The v0.1.0 of the Assam repo was under MIT / CC BY 4.0 and cannot be withdrawn; this repo is non-commercial from the start.
6. **After release.** Watch issues; publish corrections with their date; do not edit published numbers without a CHANGELOG line.
