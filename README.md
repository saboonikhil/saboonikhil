<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/profile-header-dark.svg" />
    <img width="100%" src="assets/profile-header-light.svg" alt="Nikhil Saboo. End-to-end systems, from data to interface, where focused AI agents work within clear limits. 433 merged pull requests, 96% merge rate, nearly 4 years on one production indexer, 83 pull requests reviewed." />
  </picture>
</p>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/trust-panel-dark.svg" /><img width="100%" src="assets/trust-panel-light.svg" alt="Trust is built in. The more software acts on its own, the tighter its boundaries should be. Least access: Only the calls a delegate needs. Safe uploads: Checked, capped and contained. Rehearse first: Test replies before anyone sees them. Leave a trail: Actions and skips are explained." /></picture>
</p>

<p align="center">
  <a href="https://github.com/saboonikhil/zeitgeist-subsquid"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-zeitgeist-dark.svg" /><img width="50%" src="assets/card-zeitgeist-light.svg" alt="Zeitgeist indexer (2021–2025 · 340+ merged PRs). Turns raw chain events into the balances and prices markets run on. Checked against the chain: Every indexed balance is reconciled. Guards the funds: Payout bot stops at a daily cap." /></picture></a><a href="https://github.com/saboonikhil/kahwa"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-kahwa-dark.svg" /><img width="50%" src="assets/card-kahwa-light.svg" alt="Kahwa (Self-hosted · Session to dashboard). An inbox that answers for you and knows when to stay quiet. Steps aside for people: Silent for 24h after a manual reply. No action without approval: Only published workflows run." /></picture></a>
</p>

<details>
<summary><picture><source media="(prefers-color-scheme: dark)" srcset="assets/toggle-stories-dark.svg" /><img align="middle" width="97%" src="assets/toggle-stories-light.svg" alt="See how these were built" /></picture></summary>
<br />
<p align="center"><a href="https://github.com/saboonikhil/zeitgeist-subsquid/tree/main/scripts/validate"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/story-indexer-dark.svg" /><img width="100%" src="assets/story-indexer-light.svg" alt="How the indexer held up for years. Pipeline: Chain events, Decode by version, Batch in memory, PostgreSQL, GraphQL API, Apps &amp; alerts. Reconciliation scripts compare every indexed balance with the chain. A payout bot checks each deposit, pays an account once, and stops at a daily cap. The pipeline handles 20+ runtime versions, survived the FireSquid and ArrowSquid migrations, and its alerts skip repeats." /></picture></a></p>
<p align="center"><a href="https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/408"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/story-rollback-dark.svg" /><img width="50%" src="assets/story-rollback-light.svg" alt="The rollback story, 2023. Balance changes collect in memory and are written once per batch. Jun 19: Shipped. Batched token writes. Jun 20: Reverted. Pulled it the next day. Jul 2: Shipped again. Saved balances earlier." /></picture></a><a href="https://github.com/saboonikhil/kahwa/blob/main/src/services/workflowInboundAutomation.ts"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/story-kahwa-dark.svg" /><img width="50%" src="assets/story-kahwa-light.svg" alt="Inside Kahwa. When it replies: Only one-to-one chats, 30 quiet seconds first, At most once per 5 minutes, No replies to old backlog. How it stays up: Retries with backoff, Restores itself on boot, Streams chats as they load, Backs off after a failed sync." /></picture></a></p>
<p align="center"><a href="https://github.com/saboonikhil/Drag-API"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/also-drag-dark.svg" /><img width="50%" src="assets/also-drag-light.svg" alt="Also built: Drag. Ride booking for riders and operators." /></picture></a><a href="https://github.com/zeitgeistpm/tools"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/also-sdk-dark.svg" /><img width="50%" src="assets/also-sdk-light.svg" alt="Also built: Zeitgeist SDK. Client libraries kept in step with the chain." /></picture></a></p>

<details>
<summary><picture><source media="(prefers-color-scheme: dark)" srcset="assets/toggle-links-dark.svg" /><img align="middle" width="97%" src="assets/toggle-links-light.svg" alt="Browse the source links" /></picture></summary>
<br />
<p><b>Indexer</b><br />
<a href="https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/397"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/indexer-payout-bot-dark.svg" /><img height="36" src="assets/links/indexer-payout-bot-light.svg" alt="Payout bot" /></picture></a>
<a href="https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/352"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/indexer-batching-dark.svg" /><img height="36" src="assets/links/indexer-batching-light.svg" alt="Batching" /></picture></a>
<a href="https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/399"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/indexer-first-attempt-dark.svg" /><img height="36" src="assets/links/indexer-first-attempt-light.svg" alt="First attempt" /></picture></a>
<a href="https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/404"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/indexer-revert-dark.svg" /><img height="36" src="assets/links/indexer-revert-light.svg" alt="Revert" /></picture></a>
<a href="https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/166"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/indexer-firesquid-dark.svg" /><img height="36" src="assets/links/indexer-firesquid-light.svg" alt="FireSquid" /></picture></a>
<a href="https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/478"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/indexer-arrowsquid-dark.svg" /><img height="36" src="assets/links/indexer-arrowsquid-light.svg" alt="ArrowSquid" /></picture></a>
<a href="https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/372"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/indexer-alerts-dark.svg" /><img height="36" src="assets/links/indexer-alerts-light.svg" alt="Alerts" /></picture></a></p>
<p><b>Kahwa</b><br />
<a href="https://github.com/saboonikhil/kahwa/blob/main/src/services/whatsappLinkService.ts"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/kahwa-session-handling-dark.svg" /><img height="36" src="assets/links/kahwa-session-handling-light.svg" alt="Session handling" /></picture></a></p>
<p><b>Safeguards</b><br />
<a href="https://github.com/zeitgeistpm/zeitgeist/pull/1343"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/safeguards-permissions-dark.svg" /><img height="36" src="assets/links/safeguards-permissions-light.svg" alt="Permissions" /></picture></a>
<a href="https://github.com/saboonikhil/kahwa/blob/main/src/config/workflowUploads.ts"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/safeguards-uploads-dark.svg" /><img height="36" src="assets/links/safeguards-uploads-light.svg" alt="Uploads" /></picture></a>
<a href="https://github.com/saboonikhil/kahwa/blob/main/src/server.ts"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/safeguards-dry-runs-dark.svg" /><img height="36" src="assets/links/safeguards-dry-runs-light.svg" alt="Dry runs" /></picture></a>
<a href="https://github.com/saboonikhil/kahwa/blob/main/src/services/workflowInboundAutomation.ts"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/safeguards-logs-dark.svg" /><img height="36" src="assets/links/safeguards-logs-light.svg" alt="Logs" /></picture></a></p>
<p><b>More repos</b><br />
<a href="https://github.com/saboonikhil/Drag-User"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/more-repos-drag-rider-dark.svg" /><img height="36" src="assets/links/more-repos-drag-rider-light.svg" alt="Drag rider" /></picture></a>
<a href="https://github.com/saboonikhil/Drag-Partner"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/more-repos-drag-operator-dark.svg" /><img height="36" src="assets/links/more-repos-drag-operator-light.svg" alt="Drag operator" /></picture></a>
<a href="https://github.com/zeitgeistpm/sdk-next"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/more-repos-sdk-next-dark.svg" /><img height="36" src="assets/links/more-repos-sdk-next-light.svg" alt="sdk-next" /></picture></a>
<a href="https://github.com/zeitgeistpm/ui"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/more-repos-zeitgeist-ui-dark.svg" /><img height="36" src="assets/links/more-repos-zeitgeist-ui-light.svg" alt="Zeitgeist UI" /></picture></a></p>
</details>
</details>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=saboonikhil&theme=github_dark" />
    <img src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=saboonikhil&theme=github" alt="GitHub stats" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-streak-stats.herokuapp.com/?user=saboonikhil&theme=dark&hide_border=true" />
    <img src="https://github-readme-streak-stats.herokuapp.com/?user=saboonikhil&theme=default&hide_border=true" alt="GitHub streak stats" />
  </picture>
</p>

<p align="center"><img width="1" height="1" alt="" src="https://komarev.com/ghpvc/?username=saboonikhil&style=pixel" /></p>
