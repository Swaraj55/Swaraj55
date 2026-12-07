<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0E1116,100:2A3340&height=170&section=header&text=Swaraj%20Kumar&fontSize=42&fontColor=B9F23C&fontAlignY=34&desc=Full-stack%20developer%20%C2%B7%20Founder%20of%20Snipify&descAlignY=54&descSize=18&animation=fadeIn" width="100%" alt="Swaraj Kumar, full-stack developer and founder of Snipify"/>

  <a href="https://snipify.in"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=2800&pause=900&color=B9F23C&center=true&vCenter=true&width=640&lines=Building+Snipify+in+public+%F0%9F%94%97;Short+links%2C+QR+codes+and+click+analytics;Angular+on+the+front%2C+Spring+Boot+on+the+back;Learning+Java%2C+Kafka+and+system+design;Say+hi+on+X+%E2%86%92+%40Swaraj_7x" alt="Building Snipify in public. Short links, QR codes and click analytics. Angular on the front, Spring Boot on the back. Learning Java, Kafka and system design."/></a>

  <p>
    <a href="https://snipify.in"><img src="https://img.shields.io/badge/Snipify-snipify.in-B9F23C?style=for-the-badge&labelColor=0E1116" alt="Snipify website"/></a>
    <a href="https://linkedin.com/in/swaraj-kumar5"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
    <a href="https://x.com/Swaraj_7x"><img src="https://img.shields.io/badge/@Swaraj__7x-000000?style=for-the-badge&logo=x&logoColor=white" alt="X (Twitter)"/></a>
  </p>
</div>

---

### 👋 About me

I'm a full-stack developer who loves turning ideas into products people actually use. I've spent most of my career on **Angular, Ionic and Node.js**, and I'm now going deeper on the backend with **Java and Spring Boot** by building my own product from scratch.

- 🔗 **Building:** [Snipify](https://snipify.in), short links, QR codes and click analytics, all in one place
- 🌱 **Learning:** Java, Spring Boot, Kafka, Redis and system design
- 💬 **Ask me about:** Angular, building APIs, and shipping a side project end to end
- 🤝 **Open to:** collaborations and interesting product work

<details>
<summary><strong>☕ More about how I work</strong> (click to open)</summary>
<br/>

- I write a short spec with acceptance criteria before I write code.
- Every change goes through its own branch, a pull request, a review and a quality gate before it ships.
- I ship in small slices and release often, with release notes for each version.
- I'm learning Spring the hard way, one file at a time, so I understand every line.

</details>

---

### 🚀 Featured: Snipify

<p>
  <a href="https://snipify.in"><img src="https://img.shields.io/website?url=https%3A%2F%2Fsnipify.in&style=flat-square&label=snipify.in&up_message=online&up_color=B9F23C&down_message=offline&labelColor=0E1116" alt="snipify.in status"/></a>
  <img src="https://img.shields.io/badge/app-coming%20soon-2A3340?style=flat-square&labelColor=0E1116" alt="App coming soon"/>
  <a href="https://x.com/snipify_in"><img src="https://img.shields.io/badge/X-@snipify__in-000000?style=flat-square&logo=x&logoColor=white" alt="Snipify on X"/></a>
  <a href="https://www.instagram.com/snipify_in/"><img src="https://img.shields.io/badge/Instagram-@snipify__in-E4405F?style=flat-square&logo=instagram&logoColor=white" alt="Snipify on Instagram"/></a>
</p>

**[snipify.in](https://snipify.in)** is a link-management platform I'm building solo and in public.

- ✅ **Live now:** the website
- ⏳ **Coming soon:** the app, with short links, QR codes and click analytics

<details>
<summary><strong>🧩 How Snipify is built</strong> (click to see the architecture)</summary>
<br/>

```mermaid
flowchart LR
    U([Visitor]) -->|HTTPS| CF[Cloudflare<br/>DNS + Pages]
    CF --> FE[Angular app<br/>Material + NgRx]
    FE -.->|REST + JWT| AUTH[Spring Boot<br/>authorization server]
    AUTH -.-> PG[(PostgreSQL<br/>Flyway migrations)]
    AUTH -.-> RD[(Redis)]
    AUTH -.-> KF{{Kafka events}}

    classDef live fill:#B9F23C,stroke:#0E1116,color:#0E1116
    classDef soon fill:#2A3340,stroke:#B9F23C,color:#E6E8EB
    class CF,FE live
    class AUTH,PG,RD,KF soon
```

🟩 **Lime:** live today · ⬛ **Dark:** in progress

</details>

<details>
<summary><strong>📜 Build log</strong> (click to see what shipped)</summary>
<br/>

| Date | Milestone |
|---|---|
| Dec 2026 | 🌐 **snipify.in goes live** on Cloudflare, with HTTPS and email on the domain |
| Dec 2026 | 🔎 Search and share basics: a sitemap, Google indexing, and link previews on X and WhatsApp |
| Dec 2026 | ♿ Accessibility: keyboard focus is now visible in the footer |
| Next | 🔗 The app: create and manage short links |

</details>

---

### 💻 Tech stack

<div align="center">

**Frontend**<br/>
<a href="https://angular.dev" title="Angular"><img src="https://skillicons.dev/icons?i=angular&theme=dark" width="44" alt="Angular"/></a> <a href="https://www.typescriptlang.org" title="TypeScript"><img src="https://skillicons.dev/icons?i=ts&theme=dark" width="44" alt="TypeScript"/></a> <a href="https://developer.mozilla.org/docs/Web/JavaScript" title="JavaScript"><img src="https://skillicons.dev/icons?i=js&theme=dark" width="44" alt="JavaScript"/></a> <a href="https://react.dev" title="React"><img src="https://skillicons.dev/icons?i=react&theme=dark" width="44" alt="React"/></a> <a href="https://developer.mozilla.org/docs/Web/HTML" title="HTML"><img src="https://skillicons.dev/icons?i=html&theme=dark" width="44" alt="HTML"/></a> <a href="https://developer.mozilla.org/docs/Web/CSS" title="CSS"><img src="https://skillicons.dev/icons?i=css&theme=dark" width="44" alt="CSS"/></a> <a href="https://getbootstrap.com" title="Bootstrap"><img src="https://skillicons.dev/icons?i=bootstrap&theme=dark" width="44" alt="Bootstrap"/></a>

**Backend**<br/>
<a href="https://dev.java" title="Java"><img src="https://skillicons.dev/icons?i=java&theme=dark" width="44" alt="Java"/></a> <a href="https://spring.io/projects/spring-boot" title="Spring Boot"><img src="https://skillicons.dev/icons?i=spring&theme=dark" width="44" alt="Spring Boot"/></a> <a href="https://nodejs.org" title="Node.js"><img src="https://skillicons.dev/icons?i=nodejs&theme=dark" width="44" alt="Node.js"/></a> <a href="https://expressjs.com" title="Express"><img src="https://skillicons.dev/icons?i=express&theme=dark" width="44" alt="Express"/></a> <a href="https://nestjs.com" title="NestJS"><img src="https://skillicons.dev/icons?i=nestjs&theme=dark" width="44" alt="NestJS"/></a> <a href="https://kafka.apache.org" title="Apache Kafka"><img src="https://skillicons.dev/icons?i=kafka&theme=dark" width="44" alt="Apache Kafka"/></a> <a href="https://redis.io" title="Redis"><img src="https://skillicons.dev/icons?i=redis&theme=dark" width="44" alt="Redis"/></a>

**Data and DevOps**<br/>
<a href="https://www.postgresql.org" title="PostgreSQL"><img src="https://skillicons.dev/icons?i=postgres&theme=dark" width="44" alt="PostgreSQL"/></a> <a href="https://www.mongodb.com" title="MongoDB"><img src="https://skillicons.dev/icons?i=mongodb&theme=dark" width="44" alt="MongoDB"/></a> <a href="https://cassandra.apache.org" title="Apache Cassandra"><img src="https://skillicons.dev/icons?i=cassandra&theme=dark" width="44" alt="Apache Cassandra"/></a> <a href="https://www.docker.com" title="Docker"><img src="https://skillicons.dev/icons?i=docker&theme=dark" width="44" alt="Docker"/></a> <a href="https://nginx.org" title="Nginx"><img src="https://skillicons.dev/icons?i=nginx&theme=dark" width="44" alt="Nginx"/></a> <a href="https://www.jenkins.io" title="Jenkins"><img src="https://skillicons.dev/icons?i=jenkins&theme=dark" width="44" alt="Jenkins"/></a> <a href="https://www.cloudflare.com" title="Cloudflare"><img src="https://skillicons.dev/icons?i=cloudflare&theme=dark" width="44" alt="Cloudflare"/></a> <a href="https://git-scm.com" title="Git"><img src="https://skillicons.dev/icons?i=git&theme=dark" width="44" alt="Git"/></a>
**Mobile:** Ionic · **Charts:** Chart.js · **Realtime:** Socket.io

<sub>Tip: click an icon to visit its docs.</sub>

</div>

---

### 📊 GitHub activity

<div align="center">
  <img width="49%" src="https://raw.githubusercontent.com/Swaraj55/Swaraj55/output/stats.svg" alt="GitHub stats for the last 12 months"/>
  <img width="49%" src="https://raw.githubusercontent.com/Swaraj55/Swaraj55/output/languages.svg" alt="Top languages in my public repos"/>
</div>

<div align="center">
  <img width="99%" src="https://raw.githubusercontent.com/Swaraj55/Swaraj55/output/heatmap.svg" alt="Contribution calendar for the last 12 months"/>
</div>

<div align="center">
  <img width="49%" src="https://raw.githubusercontent.com/Swaraj55/Swaraj55/output/weekdays.svg" alt="Contributions by weekday"/>
  <img width="49%" src="https://streak-stats.demolab.com/?user=Swaraj55&hide_border=true&background=0E1116&stroke=B9F23C&ring=B9F23C&fire=B9F23C&currStreakLabel=B9F23C&sideLabels=E6E8EB&dates=8B9199&currStreakNum=E6E8EB&sideNums=E6E8EB&border_radius=12" alt="GitHub streak"/>
</div>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Swaraj55/Swaraj55/output/snake-dark.svg"/>
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Swaraj55/Swaraj55/output/snake-light.svg"/>
    <img src="https://raw.githubusercontent.com/Swaraj55/Swaraj55/output/snake-dark.svg" alt="A snake eating my contribution graph"/>
  </picture>

  <sub>Cards are drawn by my own GitHub Action and refresh every 12 hours.</sub>
</div>

---

<div align="center">

If my work helps you, you can [buy me a coffee ☕](https://buymeacoffee.com/swaraj)

<img src="https://komarev.com/ghpvc/?username=Swaraj55&color=0E1116&style=flat-square&label=Profile+views" alt="Profile views"/>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2A3340,100:0E1116&height=90&section=footer" width="100%" alt=""/>

</div>
