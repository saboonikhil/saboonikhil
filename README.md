<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg" />
    <img width="100%" src="assets/header-light.svg" alt="Nikhil Saboo. End-to-end systems, from data to interface, where focused AI agents work within clear limits. 433 merged pull requests, 96% merge rate, nearly 4 years on one production indexer, 83 pull requests reviewed." />
  </picture>
</p>

<p align="right">
  <img alt="Profile views" src="https://komarev.com/ghpvc/?username=saboonikhil&label=Profile%20views&color=2F81F7&style=for-the-badge" />
</p>

<table>
<tr>
<td width="50%" valign="top">

### ⛓️ [Zeitgeist indexer](https://github.com/saboonikhil/zeitgeist-subsquid)

<sub>2021–2025 · 340+ merged PRs</sub>

Turns raw blockchain events into the balances and prices a prediction market runs on.

- **Checked against the chain.** [Scripts](https://github.com/saboonikhil/zeitgeist-subsquid/tree/main/scripts/validate) compare every indexed balance with the source.
- **Pays out within limits.** A [bot](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/397) checks each deposit, pays an account once, and stops at a daily cap.

<details>
<summary><b>The rollback story</b></summary>

Balance changes [collect in memory](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/352) and are written once per batch. I [extended that to token balances](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/399), [reverted it](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/404) the next day, and [shipped it again](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/408) under two weeks later. The fix saved balances before the handlers that needed them ran.

</details>
<details>
<summary><b>How it held up for years</b></summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pipeline-dark.svg" />
  <img width="344" src="assets/pipeline-light.svg" alt="Chain events are decoded by runtime version, batched in memory, stored in PostgreSQL, and served over GraphQL to apps, the SDK and alerts." />
</picture>

- Decodes events from 20+ runtime versions.
- Survived two framework migrations: [FireSquid](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/166) and [ArrowSquid](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/478).
- Alerts [remember what they sent](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/372) and skip repeats.
- On the chain itself, I [updated the permissions](https://github.com/zeitgeistpm/zeitgeist/pull/1343) that let a delegated account trade.

</details>

<br />
</td>
<td width="50%" valign="top">

### 💬 [Kahwa](https://github.com/saboonikhil/kahwa)

<sub>Self-hosted · Session to dashboard</sub>

An inbox that answers customers for you and knows when to stay quiet.

- **Steps aside for people.** [Auto-replies](https://github.com/saboonikhil/kahwa/blob/main/src/services/workflowInboundAutomation.ts) go silent for 24h after a manual reply.
- **Acts only with approval.** Workflows run after publishing, stick to one job, and log why they acted or held back.

<details>
<summary><b>When it decides to reply</b></summary>

- Only answers one-to-one chats.
- Waits for 30 quiet seconds.
- Replies at most once every 5 minutes per chat.
- Ignores older messages after a restart.
- Can be dry-run in development before anything is sent.

</details>
<details>
<summary><b>How it stays up</b></summary>

- The [session](https://github.com/saboonikhil/kahwa/blob/main/src/services/whatsappLinkService.ts) retries with backoff and restores on boot.
- Chats load in the background and stream to the dashboard.
- After a failed chat sync, it holds off before retrying.

</details>

<br />
</td>
</tr>
</table>

<p align="center">
  <b>Also built</b> &nbsp;·&nbsp; 🚕 Drag ride booking: <a href="https://github.com/saboonikhil/Drag-API">API</a>, <a href="https://github.com/saboonikhil/Drag-User">rider</a>, <a href="https://github.com/saboonikhil/Drag-Partner">operator</a> &nbsp;·&nbsp; 🧰 Zeitgeist SDK and app: <a href="https://github.com/zeitgeistpm/tools">tools</a>, <a href="https://github.com/zeitgeistpm/sdk-next">sdk-next</a>, <a href="https://github.com/zeitgeistpm/ui">ui</a>
</p>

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

