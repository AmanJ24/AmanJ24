<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/banner-m.svg">
  <img src="assets/banner.svg" width="100%" alt="Aman Jangir, application security. A pixel hero defeats three bosses: bad assumption, missing check and trusted input.">
</picture>
</p>

<p align="center">
  <a href="https://amanjangir.pro"><img src="assets/btn-portfolio.svg" height="40" alt="Portfolio"></a>
  <a href="https://linkedin.com/in/aman-jangir"><img src="assets/btn-linkedin.svg" height="40" alt="LinkedIn"></a>
  <a href="https://tryhackme.com/p/AmanJ24"><img src="assets/btn-tryhackme.svg" height="40" alt="TryHackMe"></a>
  <a href="mailto:work.amanjangir@gmail.com"><img src="assets/btn-email.svg" height="40" alt="Email me"></a>
</p>

Hi, I'm Aman. I build security software, then go looking for the part that fails. I'm a BCA graduate from Jaipur looking for my first **Application Security** or **Product Security** role.

**Jump to:** [Player](#player-1) · [Levels](#levels) · [World map](#world-map) · [Inventory](#inventory) · [Trophies](#trophy-room) · [Side quests](#side-quests) · [Contact](#continue)

## Player 1

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/player-m.svg">
  <img src="assets/player.svg" width="100%" alt="Player card. Class: AppSec engineer. Level: 1, fresher. Base: Jaipur, will relocate. Training: BCA, CGPA 9.6. Rank: TryHackMe top 1%. Quest: first AppSec role.">
</picture>
</p>

I got into security by breaking something I wasn't supposed to, then wanting to know why it worked. Now I build the kind of systems that usually go wrong (logins, tenant boundaries, signing, data pipelines) so I know where the weak spots hide.

**How I play**

- I start with the threat model, not the feature list.
- I put the check on the server and in the database, not only in the interface.
- I test the "someone else's data" case before the happy path.
- I say what a project doesn't do. Each level's notes end with its known limits.
- I build with AI coding tools. The architecture, security assumptions and testing are my job.

## Levels

### Level 1: PhishGuard

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/level-phishguard-m.svg">
  <img src="assets/level-phishguard.svg" width="100%" alt="PhishGuard: door A opens with 200 OK, another team's door B answers 404.">
</picture>
</p>

A phishing simulation platform for many organisations at once. It runs on top of GoPhish, which has no idea of separate tenants, so I put an authorization layer in front of it.

- **The boss:** one customer reading another customer's campaigns.
- **The move:** every request goes through a server-side proxy that checks the session, the role and who owns the resource.
- **The detail I like:** someone else's campaign returns `404`, the same as one that doesn't exist, so nobody can probe for valid IDs.

<details>
<summary><b>Open the level notes</b></summary>

| The request | What the proxy answers |
| --- | --- |
| No session | `401` |
| Viewer tries to create, edit or delete | `403` |
| Resource belongs to another tenant | `404` |
| Too many requests from one organisation | `429` |
| Your own resource | Forwarded to GoPhish |

- Lists are filtered too, so you only ever see your own items.
- GoPhish and the database are two separate stores. If the ownership record fails to save, the new GoPhish resource is deleted again so the two never disagree.
- Admins can debug a tenant's view with a signed, expiring token (HMAC-SHA256) instead of that tenant's password.
- Jest tests cover cross-tenant access.

**Stack:** Next.js 15, TypeScript, PostgreSQL, Prisma, GoPhish, Docker Compose

**Known limits:** the repo is private and the platform isn't publicly deployed. I'm happy to walk you through it.

</details>

### Level 2: Entrustory

<p>
<a href="https://entrustory.vercel.app">
<picture>
  <source media="(max-width: 600px)" srcset="assets/level-entrustory-m.svg">
  <img src="assets/level-entrustory.svg" width="100%" alt="Entrustory: a slime touches one block and the seal breaks.">
</picture>
</a>
</p>

Proves a document hasn't changed, without asking you to trust whoever stores it. [Try it live](https://entrustory.vercel.app) or [read the code](https://github.com/AmanJ24/entrustory).

- **The boss:** a file that was quietly edited after everyone agreed on it.
- **The move:** hash it in the browser, build a Merkle tree, sign the root on the server.
- **The detail I like:** signed records can't be edited or deleted, because the database itself refuses. It doesn't depend on the app behaving.

<details>
<summary><b>Open the level notes</b></summary>

```
file ──▶ SHA-256 in your browser ──▶ Merkle tree ──▶ Ed25519 signature ──▶ append-only record
         (contents never leave)                      (key stays on the server)
```

- Signing needs a logged-in session. An open signing endpoint would sign anything for anyone.
- PostgreSQL triggers block `UPDATE` and `DELETE` on signed versions.
- Anyone can check a certificate on a public page, with no account.
- There's also a command line tool for batches, PDF certificates with QR codes, and a demo mode that never touches the real backend.

**Stack:** React 19, TypeScript, Vite, Tailwind, Supabase, PostgreSQL, Ed25519

**Known limits:** the blockchain anchoring step is simulated today. Real testnet anchoring is on the roadmap.

</details>

### Level 3: BlackSignal

<p>
<a href="https://github.com/AmanJ24/BlackSignal">
<picture>
  <source media="(max-width: 600px)" srcset="assets/level-blacksignal-m.svg">
  <img src="assets/level-blacksignal.svg" width="100%" alt="BlackSignal: an item moves through four rooms and gets a sample score of 86.">
</picture>
</a>
</p>

A threat intelligence pipeline. It pulls indicators out of raw text, looks them up, and gives each one a score from 0 to 100. [Read the code](https://github.com/AmanJ24/BlackSignal).

- **The boss:** a risk score nobody can explain.
- **The move:** four stages (collect, normalize, enrich, score), with every signal behind the score shown next to it.
- **The detail I like:** each job gets its own Tor circuit, so separate lookups don't share a path.

<details>
<summary><b>Open the level notes</b></summary>

- Extracts indicators with regex and spaCy, then enriches them with services such as VirusTotal, AbuseIPDB and Shodan.
- Tags findings with MITRE ATT&CK techniques and shows everything on a live Flask dashboard.
- Docker setup runs as a non-root user, with Tor-only traffic by default.
- 35 tests.

**Two bugs worth telling you about**

1. The Bitcoin address pattern returned only the first characters (`1`, `3` or `bc1`), not the address. The old tests passed because they counted matches instead of checking them. Now they check the value.
2. The Tor connection ignored its configured host and always used localhost. It worked on my machine and broke in Docker.

**Stack:** Python, asyncio, Tor, spaCy, Flask, Socket.IO, Docker

**Known limits:** ATT&CK mapping is keyword-based and covers 7 techniques. The demo runs on data I generated, not live dark web content.

</details>

### Bonus levels

| Repo | What it does |
| --- | --- |
| [reconbolt](https://github.com/AmanJ24/reconbolt) | Recon platform: subdomains, ports, takeover checks and vulnerability scans, with a CLI, an API and a React dashboard |
| [Vuln_Story](https://github.com/AmanJ24/Vuln_Story) | Turns Burp Suite XML exports into reports that people can read, as HTML or PDF |
| [Passcodes](https://github.com/AmanJ24/Passcodes) | My notes from the OverTheWire wargames |

## World map

Every tile is one day. The brighter the tile, the more I did. These images are redrawn from GitHub's data every day.

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/map-m.svg">
  <img src="assets/map.svg" width="100%" alt="Contribution calendar for the last year, with a pixel hero walking across it.">
</picture>
</p>

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/stats-m.svg">
  <img src="assets/stats.svg" width="100%" alt="Contributions this year, current streak, best streak, active days, best day and all-time total.">
</picture>
</p>

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/months-m.svg">
  <img src="assets/months.svg" width="100%" alt="Contributions per month as brick towers. The same numbers are in the table below.">
</picture>
</p>

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/languages-m.svg">
  <img src="assets/languages.svg" width="100%" alt="Share of each language in my public repos.">
</picture>
</p>

<details>
<summary><b>See the numbers as a table</b></summary>

<!--months-->

| Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 17 | 8 | 17 | 26 | 12 | 30 | 4 | 1 | 152 | 63 | 135 | 336 |

In the last 12 months, public commits: **128**. Pull requests opened: **3**. Public repos of my own: **9**.

<!--/months-->

Totals include private work, where GitHub shows the count but not the content.

</details>

## Inventory

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/inventory-m.svg">
  <img src="assets/inventory.svg" width="100%" alt="Testing: Burp Suite, Nmap, Wireshark, ffuf. Defense: access control, multi-tenancy, applied crypto, API security. Languages: TypeScript, Python, SQL, Bash. Building: Next.js, React, Node.js, PostgreSQL, Docker, Linux.">
</picture>
</p>

Also in the bag: Supabase, Prisma, Tailwind, Flask, MITRE ATT&CK and the OWASP Top 10. My daily machine runs EndeavourOS.

## Trophy room

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/trophies-m.svg">
  <img src="assets/trophies.svg" width="100%" alt="TryHackMe top 1%, Jr Penetration Tester path, Offensive Pentesting path, and 550+ players at CTF2026-JNU.">
</picture>
</p>

- **TryHackMe:** top 1%, 280+ rooms, with the Jr Penetration Tester and Offensive Pentesting paths finished.
- **CTFs played:** Hack The Box Apocalypse 2025, TryHackMe Industrial Intrusion and HoneyNet Collapse.
- **CTF hosted:** CTF2026-JNU, with 42 challenges in 6 categories.

## Side quests

- **[BountyCraft Skills](https://github.com/AmanJ24/claude-bountycraft-skills).** 27 guides for AI agents and people, one per web vulnerability class. Each covers how to spot it, test for it and report it, built from public writeups and tried against PortSwigger labs.
- **CTF2026-JNU.** I was on the core team that ran our university CTF on a platform we built ourselves. I looked after its infrastructure and security.
- **Monkeytype.** Two fixes to the open source typing site: [error highlighting for Tamil characters](https://github.com/monkeytypegame/monkeytype/pull/8549) (<!--pr8549-->in review<!--/pr8549-->) and [missing accents in the big Italian word lists](https://github.com/monkeytypegame/monkeytype/pull/8551) (<!--pr8551-->in review<!--/pr8551-->).
- **Freelance.** Online stores for Indian brands, including payment gateway integration. Client names are under NDA.

## Continue?

<p>
<a href="mailto:work.amanjangir@gmail.com">
<picture>
  <source media="(max-width: 600px)" srcset="assets/ending-m.svg">
  <img src="assets/ending.svg" width="100%" alt="Continue? Insert one job offer. Click to send a message.">
</picture>
</a>
</p>

Hiring for AppSec or Product Security, or want to compare notes? Write to [work.amanjangir@gmail.com](mailto:work.amanjangir@gmail.com). I'm open to full-time roles and internships, remote or anywhere in India.

<sub>Every image here is an SVG drawn by the Python scripts in <a href="tools">tools</a>. Font: Press Start 2P, SIL Open Font License.</sub>
