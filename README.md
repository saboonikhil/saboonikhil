<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/profile-header-dark.svg" />
    <img width="100%" src="assets/profile-header-light.svg" alt="Nikhil Saboo. End-to-end systems, from data to interface, where focused AI agents work within clear limits. 433 merged pull requests, 96% merge rate, nearly 4 years on one production indexer, 83 pull requests reviewed." />
  </picture>
</p>

<table>
<tr>
<td colspan="4"><img align="right" alt="Profile views" src="https://komarev.com/ghpvc/?username=saboonikhil&label=Views&color=2F81F7&style=flat-square" /><b>🛡️ Trust is built in</b><br /><sub>The more software acts on its own, the tighter its boundaries should be.</sub></td>
</tr>
<tr>
<td width="25%" valign="top" align="center"><b>Least access</b><br /><sub>Delegated accounts get <a href="https://github.com/zeitgeistpm/zeitgeist/pull/1343">only the calls they need</a>.</sub></td>
<td width="25%" valign="top" align="center"><b>Contained uploads</b><br /><sub>Files are type-checked, size-capped and <a href="https://github.com/saboonikhil/kahwa/blob/main/src/config/workflowUploads.ts">kept inside their folder</a>.</sub></td>
<td width="25%" valign="top" align="center"><b>Rehearse first</b><br /><sub>Replies can be <a href="https://github.com/saboonikhil/kahwa/blob/main/src/server.ts">dry-run</a> before they reach anyone.</sub></td>
<td width="25%" valign="top" align="center"><b>Leave a trail</b><br /><sub>Workflows <a href="https://github.com/saboonikhil/kahwa/blob/main/src/services/workflowInboundAutomation.ts">log why they acted or held back</a>.</sub></td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top">

### ⛓️ [Zeitgeist indexer](https://github.com/saboonikhil/zeitgeist-subsquid)

<sub>2021–2025 · 340+ merged PRs</sub>

Turns raw blockchain events into the balances and prices a prediction market runs on.

- **Checked against the chain.** [Scripts](https://github.com/saboonikhil/zeitgeist-subsquid/tree/main/scripts/validate) compare every indexed balance with the source.
- **Guards the funds.** A [bot](https://github.com/zeitgeistpm/zeitgeist-subsquid/pull/397) checks each deposit, pays an account once, and stops at a daily cap.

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

</details>

<br />
</td>
<td width="50%" valign="top">

### 💬 [Kahwa](https://github.com/saboonikhil/kahwa)

<sub>Self-hosted · Session to dashboard</sub>

An inbox that answers customers for you and knows when to stay quiet.

- **Steps aside for people.** [Auto-replies](https://github.com/saboonikhil/kahwa/blob/main/src/services/workflowInboundAutomation.ts) go silent for 24h after a manual reply.
- **No action without approval.** Workflows run after publishing and stick to one job.

<details>
<summary><b>When it decides to reply</b></summary>

- Only answers one-to-one chats.
- Waits for 30 quiet seconds.
- Replies at most once every 5 minutes per chat.
- Ignores older messages after a restart.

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

