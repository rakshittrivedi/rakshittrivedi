<!-- =========================================================
     RAKSHIT.exe // AI/ML Engineer • Research Enthusiast
     GitHub Profile README — https://github.com/rakshittrivedi
     Native GitHub Dark / Light Mode via picture media queries
========================================================== -->

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-swing-dark.gif" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-swing-light.gif" />
  <img src="./assets/hero-swing-dark.gif" alt="RAKSHIT.exe — Rakshit Trivedi interactive pixel-art hero: rooftop coding, launching grappling line, swinging across AI/ML/RL, Healthcare EEG, and Agentic Builder nodes" width="100%" />
</picture>

<br/><br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/additional-assets/hero-typing.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/additional-assets/hero-typing-light.svg" />
  <img src="./assets/additional-assets/hero-typing.svg" alt="Exploring intelligence. Engineering possibilities. Building what comes next." width="760" />
</picture>

<br/><br/>

<a href="#03--featured-projects"><img src="https://img.shields.io/badge/FOCUS-AI%20%26%20RL%20Research-0C232A?style=flat-square&logo=pytorch&logoColor=52E0D0" alt="Focus: AI & RL Research"/></a>&nbsp;
<a href="#02--the-research-lab"><img src="https://img.shields.io/badge/DOMAIN-Healthcare%20%26%20Agentic%20AI-0C232A?style=flat-square&logo=readthedocs&logoColor=52E0D0" alt="Domain: Healthcare & Agentic AI"/></a>&nbsp;
<a href="https://portfolio-taupe-rho-67.vercel.app"><img src="https://img.shields.io/badge/PORTFOLIO-LIVE%20SITE-0C232A?style=flat-square&logo=vercel&logoColor=52E0D0" alt="Portfolio"/></a>

<br/><br/>

<sub><a href="#01--about-me"><code>ABOUT</code></a> &nbsp;·&nbsp; <a href="#02--the-research-lab"><code>RESEARCH LAB</code></a> &nbsp;·&nbsp; <a href="#03--featured-projects"><code>PROJECTS</code></a> &nbsp;·&nbsp; <a href="#04--technical-arsenal"><code>ARSENAL</code></a> &nbsp;·&nbsp; <a href="#05--beyond-engineering--the-pixel-corner"><code>PIXEL CORNER</code></a> &nbsp;·&nbsp; <a href="#06--github-analytics"><code>ANALYTICS</code></a> &nbsp;·&nbsp; <a href="#07--lets-connect"><code>CONNECT</code></a></sub>

<br/>

<sub>*Auto-adapts to GitHub **Dark** &amp; **Light** appearance settings.*</sub>

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/additional-assets/divider-pulse.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/additional-assets/divider-pulse-light.svg" />
  <img src="./assets/additional-assets/divider-pulse.svg" width="100%" alt="" />
</picture>

## `01` / ABOUT ME

```python
class RakshitTrivedi:
    def __init__(self):
        self.handle    = "RAKSHIT.exe"
        self.role      = "AI/ML Engineer | Research Enthusiast"
        self.secondary = "Technology Innovator | Entrepreneur | Builder"
        self.education = "B.Tech in Computer Science (AI Specialization)"
        self.focus     = [
            "Machine Learning & Deep Learning",
            "Reinforcement Learning Experimentation",
            "Applied AI Research (Healthcare)",
            "Agentic AI & Intelligent Systems",
            "Entrepreneurship & Technology Products",
        ]

    def tagline(self):
        return "Exploring intelligence. Engineering possibilities. Building what comes next."
```

I am a Computer Science undergraduate specializing in **Artificial Intelligence**, focused on understanding the principles behind intelligent systems and turning research ideas into working software.

- **Research-driven engineering:** Designing reproducible ML pipelines, reinforcement learning testbeds, and applied AI experiments grounded in real datasets.
- **Systems builder:** Translating concepts into end-to-end products — from biosignal frameworks to real-time IoT telemetry dashboards and interactive web experiences.
- **Currently exploring:** **Agentic AI**, reinforcement learning for complex decision-making, and scalable AI-enabled products.
- **Mindset:** *"Not gifted, just gritted."* — Learn deeply, test honestly, ship thoughtfully.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/additional-assets/divider-eeg.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/additional-assets/divider-eeg-light.svg" />
  <img src="./assets/additional-assets/divider-eeg.svg" width="100%" alt="" />
</picture>

## `02` / THE RESEARCH LAB

<div align="center">

<img src="./assets/research-visual.png" alt="Research Lab Visualization — Biosignal Stream to Latent Features to Neural & RL Policy Space" width="100%" />

</div>

<br/>

| Domain | Focus Areas & Exploration |
|:---|:---|
| **Machine Learning** | Leakage-free pipelines, classification, feature engineering, model evaluation |
| **Deep Learning** | Spatiotemporal neural architectures (EEGNet, DeepConvNet, ShallowConvNet) |
| **Reinforcement Learning** | DQN, PPO, A2C, A3C, contextual-bandit formulation, reward shaping |
| **Ensemble Learning** | Multi-model stacking, boosting, SACK ensemble methodology |
| **AI in Healthcare** | Resting-state EEG analysis, Parkinson's Disease vs. Healthy Control research |
| **Intelligent Systems** | End-to-end telemetry pipelines, adaptive software architectures |
| **NLP** | Language-model-powered assistants and applied natural language workflows |
| **Agentic AI** | Autonomous reasoning loops, tool-augmented AI systems, intelligent automation |

<br/>

<details>
<summary><strong><code>▸ EXPAND</code> &nbsp; Research Hypothesis &amp; Experimental Design (EEG × RL)</strong></summary>

<br/>

- **Problem Context:** Resting-state EEG in Parkinson's Disease commonly exhibits **spectral slowing** — elevated delta (`1–4 Hz`) and theta (`4–8 Hz`) power alongside attenuated alpha (`8–12 Hz`) and beta (`12–30 Hz`) rhythms.
- **Core Questions Investigated in [`rakshittrivedi/eeg`](https://github.com/rakshittrivedi/eeg):**
  1. *Contextual-Bandit vs. Sequential MDP:* Treating independent participant recordings with `shuffle=True` and `bandit_mode=True` (zero cross-subject bootstrapping), while retaining sequential mode for temporally coupled streams.
  2. *Clinical Cost-Sensitive Reward Shaping:* Comparing symmetric, balanced, and asymmetric false-negative penalty regimes to explore screening sensitivity vs. specificity tradeoffs.
  3. *Fair Cross-Paradigm Evaluation:* Evaluating classical ML, deep EEG CNNs, and RL policies under identical subject-grouped splits (`GroupShuffleSplit`) with zero normalization leakage.
- **Clinical Note:** Intended strictly for academic research and methodological evaluation — not clinically validated for medical diagnosis.

</details>

<details>
<summary><strong><code>▸ EXPAND</code> &nbsp; EEG-RL System Architecture Pipeline</strong></summary>

<br/>

```mermaid
flowchart LR
    RAW["Raw .bdf + participants.tsv"] --> VAL["validation.py<br/>Signal & Schema Checks"]
    VAL --> PREP["feature_builder.py<br/>1–40 Hz BP · Notch · Avg Ref"]
    PREP --> WELCH["Welch PSD Features<br/>(Spectral + Clinical)"]
    PREP --> EPOCH["Fixed-Length Epochs<br/>(N, C, T)"]

    WELCH --> CLF["Classical ML<br/>GBDT · SVM · LogReg · Ridge"]
    EPOCH --> DEEP["Deep EEG CNNs<br/>EEGNet · DeepConvNet · ShallowConvNet"]
    WELCH --> RL["RL Agents (EEGEnvironment)<br/>DQN · PPO · A2C · A3C"]

    CLF & DEEP & RL --> EXP["YAML Experiment Runner<br/>CSV · TensorBoard · Checkpoints"]
    EXP --> XAI["Evaluation & Explainability<br/>Metrics · ROC · SHAP · Saliency"]
```

</details>

<details>
<summary><strong><code>▸ EXPAND</code> &nbsp; Core Reading Tracks &amp; Reference Focus</strong></summary>

<br/>

| Track | Key Topics & Architectures |
|:---|:---|
| **Deep EEG Modeling** | Compact spatiotemporal CNNs (`EEGNet`, `DeepConvNet`, `ShallowConvNet`) and spectral biomarkers |
| **Reinforcement Learning** | Value-based (`DQN`), policy-gradient & actor-critic (`PPO`, `A2C`, `A3C`), contextual bandits, reward shaping |
| **Explainable Healthcare AI** | `KernelSHAP`, permutation importance, EEG channel saliency, leakage-free clinical validation |
| **Ensemble Learning** | Multi-model stacking, boosting, and SACK ensemble classification workflows |
| **Agentic AI Systems** | Tool-use loops, edge-hosted LLM navigators, autonomous multi-step developer workflows |

</details>

<br/>

> **Research Ethos:** Prioritize clean validation splits, explainability, and honest reporting over inflated claims.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/additional-assets/divider-pulse.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/additional-assets/divider-pulse-light.svg" />
  <img src="./assets/additional-assets/divider-pulse.svg" width="100%" alt="" />
</picture>

## `03` / FEATURED PROJECTS

<div align="center">

<table>
  <tr>
    <td width="50%" align="center">
      <a href="https://github.com/rakshittrivedi/eeg">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="./assets/cards/card-eeg.svg" />
          <source media="(prefers-color-scheme: light)" srcset="./assets/cards/card-eeg-light.svg" />
          <img src="./assets/cards/card-eeg.svg" width="100%" alt="EEG x Reinforcement Learning — Modular ML, CNN & RL Framework" />
        </picture>
      </a>
    </td>
    <td width="50%" align="center">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/cards/card-parkinsons.svg" />
        <source media="(prefers-color-scheme: light)" srcset="./assets/cards/card-parkinsons-light.svg" />
        <img src="./assets/cards/card-parkinsons.svg" width="100%" alt="Parkinson's Disease Detection — SACK Ensemble Research" />
      </picture>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="https://github.com/rakshittrivedi/AquaSave-Codefiesta">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="./assets/cards/card-aquasave.svg" />
          <source media="(prefers-color-scheme: light)" srcset="./assets/cards/card-aquasave-light.svg" />
          <img src="./assets/cards/card-aquasave.svg" width="100%" alt="AquaSave — Smart Rainwater Harvesting SCADA Platform" />
        </picture>
      </a>
    </td>
    <td width="50%" align="center">
      <a href="https://github.com/rakshittrivedi/portfolio">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="./assets/cards/card-portfolio.svg" />
          <source media="(prefers-color-scheme: light)" srcset="./assets/cards/card-portfolio-light.svg" />
          <img src="./assets/cards/card-portfolio.svg" width="100%" alt="Neighbourhood Express Portfolio — TypeScript, Vite & Cloudflare Workers AI" />
        </picture>
      </a>
    </td>
  </tr>
</table>

</div>

<br/>

### Additional Selected Builds

| Project | Description | Stack |
|:---|:---|:---|
| **[smart-manufacturing-ai](https://github.com/rakshittrivedi/smart-manufacturing-ai)** | Applied machine learning notebook workflow covering feature scaling, model training, and serialized inference artifacts on a smart manufacturing dataset. | `Python` · `Jupyter` · `Scikit-learn` |
| **[manga-portfolio](https://github.com/rakshittrivedi/manga-portfolio)** | Creative manga-inspired interactive web experience with smooth motion design and containerized deployment. | `JavaScript` · `React` · `Framer Motion` · `Docker` |
| **[75DaysLeetCodeChallenge](https://github.com/rakshittrivedi/75DaysLeetCodeChallenge)** | Structured problem-solving and data structures practice in Python. | `Python` · `DSA` |
| **[pandas-eda](https://github.com/rakshittrivedi/pandas-eda)** | Exploratory data analysis sprint notebooks covering cleaning, aggregation, and insight extraction. | `Python` · `Pandas` · `Jupyter` |
| **[sql-foundations](https://github.com/rakshittrivedi/sql-foundations)** | Applied SQL analytics covering joins, CTEs, subqueries, and window functions. | `SQL` · `Analytics` |

<div align="center">

<br/>

<a href="https://github.com/rakshittrivedi?tab=repositories"><img src="https://img.shields.io/badge/EXPLORE-ALL%20REPOSITORIES-0C232A?style=for-the-badge&logo=github&logoColor=52E0D0" alt="Explore All Repositories"/></a>

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/additional-assets/divider-pulse.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/additional-assets/divider-pulse-light.svg" />
  <img src="./assets/additional-assets/divider-pulse.svg" width="100%" alt="" />
</picture>

## `04` / TECHNICAL ARSENAL

<div align="center">

**Languages**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=python,c,cpp,java,js,ts,html,css&theme=dark" />
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=python,c,cpp,java,js,ts,html,css&theme=light" />
  <img src="https://skillicons.dev/icons?i=python,c,cpp,java,js,ts,html,css&theme=dark" alt="Languages: Python, C, C++, Java, JavaScript, TypeScript, HTML, CSS" />
</picture>

<br/><br/>

**AI / ML & Data Science**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=pytorch,tensorflow,sklearn&theme=dark" />
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=pytorch,tensorflow,sklearn&theme=light" />
  <img src="https://skillicons.dev/icons?i=pytorch,tensorflow,sklearn&theme=dark" alt="AI/ML: PyTorch, TensorFlow, Scikit-learn" />
</picture>

<sub><code>NumPy</code> · <code>Pandas</code> · <code>SciPy</code> · <code>MNE-Python</code> · <code>Gymnasium</code> · <code>SHAP</code> · <code>Matplotlib</code> · <code>Seaborn</code> · <code>Jupyter</code></sub>

<br/><br/>

**Engineering, Cloud & Tools**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=git,github,linux,vscode,docker,mysql,react,nodejs,vite,vercel,cloudflare&theme=dark" />
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=git,github,linux,vscode,docker,mysql,react,nodejs,vite,vercel,cloudflare&theme=light" />
  <img src="https://skillicons.dev/icons?i=git,github,linux,vscode,docker,mysql,react,nodejs,vite,vercel,cloudflare&theme=dark" alt="Tools: Git, GitHub, Linux, VS Code, Docker, MySQL, React, Node.js, Vite, Vercel, Cloudflare" />
</picture>

<sub><code>SQL</code> · <code>Socket.IO</code> · <code>MongoDB</code> · <code>Pytest</code> · <code>Ruff</code> · <code>YAML</code></sub>

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/additional-assets/divider-pulse.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/additional-assets/divider-pulse-light.svg" />
  <img src="./assets/additional-assets/divider-pulse.svg" width="100%" alt="" />
</picture>

## `05` / BEYOND ENGINEERING &nbsp;·&nbsp; *THE PIXEL CORNER*

<table>
  <tr>
    <td align="center" width="38%">
      <img src="./assets/character.png" width="248" alt="Original pixel-art developer character with red-and-black hoodie, headphones, glasses, laptop, and glowing-eyed black cat" />
      <br/>
      <sub><code>ROOFTOP.EXE // ORIGINAL MASCOT</code></sub>
    </td>
    <td width="62%" valign="middle">

**`CURRENTLY.LOG`**

| Signal | Status |
|:---|:---|
| `BUILDING` | Applied AI systems &amp; research tooling |
| `RESEARCHING` | Reinforcement learning for EEG &amp; healthcare AI |
| `EXPLORING` | Agentic AI workflows &amp; product engineering |
| `COLLABORATING` | Hackathons (Codefiesta 5.0 · SIH26012) &amp; builders |
| `MINDSET` | *"Not gifted, just gritted."* |

<sub>Even builders need a rooftop debugging break — watch the skyline swing loop up top.</sub>

    </td>
  </tr>
</table>

<br/>

Great technology happens where **technical depth meets ambitious execution**. Outside research papers and terminals, I spend time on:

- **Entrepreneurship & Product Building** — Identifying real-world friction and designing software products worth using.
- **Hackathons & Rapid Prototyping** — Collaborating under tight deadlines (e.g., Codefiesta 5.0 · Team RudraX, SIH26012).
- **Technology Communities & Leadership** — Connecting curious builders, sharing ideas, and learning together.
- **Creative Thinking & Visual Craft** — Blending engineering rigor with memorable storytelling and interface design.

<br/>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/additional-assets/timeline.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/additional-assets/timeline-light.svg" />
  <img src="./assets/additional-assets/timeline.svg" width="100%" alt="Verified GitHub Build Milestone Timeline (2025.02 to NEXT)" />
</picture>

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/additional-assets/divider-pulse.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/additional-assets/divider-pulse-light.svg" />
  <img src="./assets/additional-assets/divider-pulse.svg" width="100%" alt="" />
</picture>

## `06` / GITHUB ANALYTICS

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/stats-card.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/stats-card-light.svg" />
  <img width="49%" src="./assets/stats-card.svg" alt="Self-hosted GitHub Telemetry Card for rakshittrivedi" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/langs-card.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/langs-card-light.svg" />
  <img width="49%" src="./assets/langs-card.svg" alt="Self-hosted Language Distribution Card for rakshittrivedi" />
</picture>

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/github-snake-light.svg" />
  <img width="100%" src="./assets/github-snake-dark.svg" alt="Animated Contribution Snake over rakshittrivedi's live 12-month GitHub contribution grid" />
</picture>

<br/>

<sub>Auto-updated every 12 hours via <code>.github/workflows/update-stats.yml</code> &nbsp;·&nbsp; <!-- LAST_SYNC:START -->`LAST_SYNC: 2026-12-31 04:56 UTC`<!-- LAST_SYNC:END --></sub>

</div>

<br/>

<details>
<summary><strong><code>▸ EXPAND</code> &nbsp; Additional Live External Telemetry (Streak &amp; Activity Graph)</strong></summary>

<br/>

<div align="center">

<img width="72%" src="https://streak-stats.demolab.com?user=rakshittrivedi&theme=transparent&hide_border=true&ring=52E0D0&fire=52E0D0&currStreakLabel=52E0D0&sideLabels=8B949E&dates=8B949E" alt="GitHub Streak Stats" />

<br/>

<img width="96%" src="https://github-readme-activity-graph.vercel.app/graph?username=rakshittrivedi&bg_color=070B10&color=8BA9B4&line=00D4C0&point=52E0D0&area=true&area_color=0B343C&hide_border=true&custom_title=Contribution%20Telemetry" alt="GitHub Contribution Graph" />

</div>

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/additional-assets/divider-pulse.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/additional-assets/divider-pulse-light.svg" />
  <img src="./assets/additional-assets/divider-pulse.svg" width="100%" alt="" />
</picture>

## `07` / LET'S CONNECT

<div align="center">

Open to **AI/ML research collaborations**, **engineering opportunities**, **hackathon teams**, and conversations about intelligent systems or ambitious products.

<br/>

<a href="https://github.com/rakshittrivedi"><img src="https://img.shields.io/badge/GITHUB-0C232A?style=for-the-badge&logo=github&logoColor=52E0D0" alt="GitHub"/></a>&nbsp;
<a href="https://www.linkedin.com/in/rakshit-trivedi-794b9234b"><img src="https://img.shields.io/badge/LINKEDIN-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>&nbsp;
<a href="https://portfolio-taupe-rho-67.vercel.app"><img src="https://img.shields.io/badge/PORTFOLIO-00BFA6?style=for-the-badge&logo=vercel&logoColor=07111A" alt="Portfolio"/></a>&nbsp;
<a href="mailto:rakshittrivedi106@gmail.com"><img src="https://img.shields.io/badge/EMAIL-161B22?style=for-the-badge&logo=gmail&logoColor=52E0D0" alt="Email"/></a>

<br/><br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/additional-assets/footer-banner.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/additional-assets/footer-banner-light.svg" />
  <img src="./assets/additional-assets/footer-banner.svg" width="100%" alt="RAKSHIT.exe — CODE | RESEARCH | INNOVATE | ACHIEVE" />
</picture>

</div>
