<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/profile-header-dark.svg" />
    <img width="100%" src="assets/profile-header-light.svg" alt="Nikhil Saboo. End-to-end systems, from data to interface, where focused AI agents work within clear limits. 433 merged pull requests, 96% merge rate, nearly 4 years on one production indexer, 83 pull requests reviewed." />
  </picture>
</p>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/trust-dark.svg" /><img width="100%" src="assets/trust-light.svg" alt="Trust is built in. The more software acts on its own, the tighter its boundaries should be. Least access: Only the calls a delegate needs. Safe uploads: Checked, capped and contained. Rehearse first: Test replies before anyone sees them. Leave a trail: Actions and skips are explained." /></picture>
</p>

<p align="center">
  <a href="https://github.com/saboonikhil/zeitgeist-subsquid"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-zeitgeist-dark.svg" /><img width="50%" src="assets/card-zeitgeist-light.svg" alt="Zeitgeist indexer (2021–2025 · 340+ merged PRs). Turns raw chain events into the balances and prices markets run on. Checked against the chain: Every indexed balance is reconciled. Guards the funds: Payout bot stops at a daily cap." /></picture></a><a href="https://github.com/saboonikhil/kahwa"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-kahwa-dark.svg" /><img width="50%" src="assets/card-kahwa-light.svg" alt="Kahwa (Self-hosted · Session to dashboard). An inbox that answers for you and knows when to stay quiet. Steps aside for people: Silent for 24h after a manual reply. No action without approval: Only published workflows run." /></picture></a>
</p>

<details>
<summary><b>The stories behind them</b></summary>

**Zeitgeist indexer**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pipeline-dark.svg" />
  <img width="344" src="assets/pipeline-light.svg" alt="Chain events are decoded by runtime version, batched in memory, stored in PostgreSQL, and served over GraphQL to apps, the SDK and alerts." />
</picture>

[Reconciliation scripts](https://github.com/saboonikhil/zeitgeist-subsquid/tree/main/scripts/validate) compare every indexed balance with the chain. A [payout bot](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/397) checks each deposit, pays an account once, and stops at a daily cap.

Balance changes [collect in memory](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/352) and are written once per batch. I [extended that to token balances](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/399), [reverted it](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/404) the next day, and [shipped it again](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/408) under two weeks later, saving balances before the handlers that needed them ran.

The pipeline decodes 20+ runtime versions, survived the [FireSquid](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/166) and [ArrowSquid](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/478) migrations, and its alerts [skip repeats](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/372).

**Kahwa.** [Auto-replies](https://github.com/saboonikhil/kahwa/blob/main/src/services/workflowInboundAutomation.ts) only answer one-to-one chats, wait for 30 quiet seconds, go out at most once every 5 minutes per chat, and ignore older messages after a restart. Each workflow does one job. The [session](https://github.com/saboonikhil/kahwa/blob/main/src/services/whatsappLinkService.ts) retries with backoff, restores on boot, and streams chats to the dashboard as they load.

**Safeguards.** [Delegated trading permissions](https://github.com/zeitgeistpm/zeitgeist/pull/1343) · [Upload handling](https://github.com/saboonikhil/kahwa/blob/main/src/config/workflowUploads.ts) · [Dry runs](https://github.com/saboonikhil/kahwa/blob/main/src/server.ts) · [Decision logs](https://github.com/saboonikhil/kahwa/blob/main/src/services/workflowInboundAutomation.ts)

**Also built.** Drag ride booking ([API](https://github.com/saboonikhil/Drag-API), [rider](https://github.com/saboonikhil/Drag-User), [operator](https://github.com/saboonikhil/Drag-Partner)) and the Zeitgeist SDK and app ([tools](https://github.com/zeitgeistpm/tools), [sdk-next](https://github.com/zeitgeistpm/sdk-next), [ui](https://github.com/zeitgeistpm/ui)).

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

<p align="center">
  <img alt="Profile views" src="https://komarev.com/ghpvc/?username=saboonikhil&label=Views&color=2F81F7&style=flat-square" />
</p>
