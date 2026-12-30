<!-- =========================================================
     RAKSHIT.exe // AI/ML Engineer • Research Enthusiast
     GitHub Profile README — https://github.com/rakshittrivedi
========================================================== -->

<div align="center">

<img src="./assets/banner.png" alt="RAKSHIT.exe — Rakshit Trivedi | AI/ML Engineer, Research Enthusiast & Builder" width="100%" />

<br/>

<img src="./assets/additional-assets/hero-typing.svg" alt="Exploring intelligence. Engineering possibilities. Building what comes next." width="760" />

<br/><br/>

<a href="#03--featured-projects"><img src="https://img.shields.io/badge/FOCUS-AI%20%26%20RL%20Research-0C232A?style=flat-square&logo=pytorch&logoColor=52E0D0" alt="Focus: AI & RL Research"/></a>&nbsp;
<a href="#02--the-research-lab"><img src="https://img.shields.io/badge/DOMAIN-Healthcare%20%26%20Agentic%20AI-0C232A?style=flat-square&logo=readthedocs&logoColor=52E0D0" alt="Domain: Healthcare & Agentic AI"/></a>&nbsp;
<a href="https://portfolio-taupe-rho-67.vercel.app"><img src="https://img.shields.io/badge/PORTFOLIO-LIVE%20SITE-0C232A?style=flat-square&logo=vercel&logoColor=52E0D0" alt="Portfolio"/></a>

<br/><br/>

<sub><a href="#01--about-me"><code>ABOUT</code></a> &nbsp;·&nbsp; <a href="#02--the-research-lab"><code>RESEARCH LAB</code></a> &nbsp;·&nbsp; <a href="#03--featured-projects"><code>PROJECTS</code></a> &nbsp;·&nbsp; <a href="#04--technical-arsenal"><code>ARSENAL</code></a> &nbsp;·&nbsp; <a href="#05--beyond-engineering--the-pixel-corner"><code>PIXEL CORNER</code></a> &nbsp;·&nbsp; <a href="#06--github-analytics"><code>ANALYTICS</code></a> &nbsp;·&nbsp; <a href="#07--lets-connect"><code>CONNECT</code></a></sub>

<br/>

</div>

<img src="./assets/additional-assets/divider-pulse.svg" width="100%" alt="" />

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

<img src="./assets/additional-assets/divider-eeg.svg" width="100%" alt="" />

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

> **Research Ethos:** Prioritize clean validation splits, explainability, and honest reporting over inflated claims.

<img src="./assets/additional-assets/divider-pulse.svg" width="100%" alt="" />

## `03` / FEATURED PROJECTS

### `01` · EEG × Reinforcement Learning

> **Modular ML & RL framework for resting-state EEG classification targeting Parkinson's Disease (PD) vs. Healthy Control (HC) research.**

- Compares **three model paradigms** under identical subject-grouped splits (`GroupShuffleSplit`) with zero normalization leakage:
  - **Classical ML:** `scikit-learn` pipelines (`GradientBoosting`, linear `SVM`, `LogisticRegression`, `RidgeClassifier`) on Welch spectral features and clinical covariates.
  - **Deep EEG Baselines:** End-to-end PyTorch spatiotemporal models (**EEGNet**, **DeepConvNet**, **ShallowConvNet**).
  - **Reinforcement Learning:** Gymnasium-compatible agents (**DQN**, **PPO**, **A2C**, **A3C**) featuring contextual-bandit classification (`bandit_mode=True`), episode shuffling, and clinical cost-sensitive reward shaping.
- Includes MNE-Python preprocessing, YAML-tracked experiment runs, **SHAP / channel saliency** explainability, Docker setup, Ruff linting, and an automated pytest suite.

**Stack:** `Python` · `PyTorch` · `MNE-Python` · `Gymnasium` · `Scikit-learn` · `SHAP` · `Docker`

<sub>*Disclaimer: Intended strictly for academic research and methodological evaluation — not clinically validated for medical diagnosis.*</sub>

<a href="https://github.com/rakshittrivedi/eeg"><img src="https://img.shields.io/badge/VIEW%20REPOSITORY-EEG--RL-00BFA6?style=for-the-badge&logo=github&logoColor=07111A" alt="View EEG-RL Repository"/></a>

---

### `02` · Parkinson's Disease Detection

> **Healthcare classification research exploring multi-model ensemble strategies.**

- Investigates the **SACK ensemble methodology** alongside systematic machine learning experimentation.
- Focused on robust classification workflows, comparative evaluation, and applied healthcare AI modeling.

**Stack:** `Python` · `Machine Learning` · `Ensemble Learning` · `Healthcare AI`

---

### `03` · Additional Selected Builds

| Project | Description | Stack |
|:---|:---|:---|
| **[AquaSave-Codefiesta](https://github.com/rakshittrivedi/AquaSave-Codefiesta)** | Smart rainwater harvesting SCADA dashboard MVP (Codefiesta 5.0 · Team RudraX) with ESP32 telemetry, rule-based leak detection, predictive depletion & weather forecasting. | `TypeScript` · `React` · `Node.js` · `Socket.IO` · `MongoDB` |
| **[portfolio](https://github.com/rakshittrivedi/portfolio)** | *Neighbourhood Express* — interactive personal portfolio ([live preview](https://portfolio-taupe-rho-67.vercel.app), target domain `rakshittrivedi.cv`) featuring an edge-deployed AI navigator powered by Cloudflare Workers. | `TypeScript` · `Vite` · `Vercel` · `Cloudflare Workers` |
| **[smart-manufacturing-ai](https://github.com/rakshittrivedi/smart-manufacturing-ai)** | Applied machine learning notebook workflow covering feature scaling, model training, and serialized inference artifacts on a smart manufacturing dataset. | `Python` · `Jupyter` · `Scikit-learn` |
| **[manga-portfolio](https://github.com/rakshittrivedi/manga-portfolio)** | Creative manga-inspired interactive web experience with smooth motion design and containerized deployment. | `JavaScript` · `React` · `Framer Motion` · `Docker` |

<div align="center">

<sub>Also exploring fundamentals via <a href="https://github.com/rakshittrivedi/75DaysLeetCodeChallenge"><code>75DaysLeetCodeChallenge</code></a> · <a href="https://github.com/rakshittrivedi/pandas-eda"><code>pandas-eda</code></a> · <a href="https://github.com/rakshittrivedi/sql-foundations"><code>sql-foundations</code></a></sub>

<br/><br/>

<a href="https://github.com/rakshittrivedi?tab=repositories"><img src="https://img.shields.io/badge/EXPLORE-ALL%20REPOSITORIES-0C232A?style=for-the-badge&logo=github&logoColor=52E0D0" alt="Explore All Repositories"/></a>

</div>

<img src="./assets/additional-assets/divider-pulse.svg" width="100%" alt="" />

## `04` / TECHNICAL ARSENAL

<div align="center">

**Languages**

<img src="https://skillicons.dev/icons?i=python,c,cpp,java,js,ts,html,css&theme=dark" alt="Languages: Python, C, C++, Java, JavaScript, TypeScript, HTML, CSS" />

<br/><br/>

**AI / ML & Data Science**

<img src="https://skillicons.dev/icons?i=pytorch,tensorflow,sklearn&theme=dark" alt="AI/ML: PyTorch, TensorFlow, Scikit-learn" />

<sub><code>NumPy</code> · <code>Pandas</code> · <code>SciPy</code> · <code>MNE-Python</code> · <code>Gymnasium</code> · <code>SHAP</code> · <code>Matplotlib</code> · <code>Seaborn</code> · <code>Jupyter</code></sub>

<br/><br/>

**Engineering, Cloud & Tools**

<img src="https://skillicons.dev/icons?i=git,github,linux,vscode,docker,mysql,react,nodejs,vite,vercel,cloudflare&theme=dark" alt="Tools: Git, GitHub, Linux, VS Code, Docker, MySQL, React, Node.js, Vite, Vercel, Cloudflare" />

<sub><code>SQL</code> · <code>Socket.IO</code> · <code>MongoDB</code> · <code>Pytest</code> · <code>Ruff</code> · <code>YAML</code></sub>

</div>

<img src="./assets/additional-assets/divider-pulse.svg" width="100%" alt="" />

## `05` / BEYOND ENGINEERING &nbsp;·&nbsp; *THE PIXEL CORNER*

<div align="center">

<table>
  <tr>
    <td align="center" width="36%">
      <img src="./assets/character.png" width="240" alt="Original pixel-art developer character with red-and-black hoodie, headphones, glasses, laptop, and glowing-eyed black cat" />
      <br/>
      <sub><code>MASCOT // ORIGINAL CHARACTER</code></sub>
    </td>
    <td align="center" width="64%">
      <img src="./assets/character.gif" width="460" alt="Seamless pixel-art animation: rooftop coding, launching grappling line, swinging across futuristic skyline, landing, and returning to laptop" />
      <br/>
      <sub><code>[ ROOFTOP MODE ]</code> → <code>[ SWING MODE ]</code> → <code>[ BACK TO BUILDING ]</code></sub>
    </td>
  </tr>
</table>

*Even builders need a rooftop debugging break.*

</div>

<br/>

Great technology happens where **technical depth meets ambitious execution**. Outside research papers and terminals, I spend time on:

- **Entrepreneurship & Product Building** — Identifying real-world friction and designing software products worth using.
- **Hackathons & Rapid Prototyping** — Collaborating under tight deadlines (e.g., Codefiesta 5.0 · Team RudraX).
- **Technology Communities & Leadership** — Connecting curious builders, sharing ideas, and learning together.
- **Creative Thinking & Visual Craft** — Blending engineering rigor with memorable storytelling and interface design.

<img src="./assets/additional-assets/divider-pulse.svg" width="100%" alt="" />

## `06` / GITHUB ANALYTICS

<div align="center">

<img width="49%" src="https://github-readme-stats-eight-theta.vercel.app/api?username=rakshittrivedi&show_icons=true&theme=transparent&hide_border=true&title_color=52E0D0&icon_color=52E0D0&text_color=C9D1D9&rank_icon=github" alt="Rakshit Trivedi's GitHub Stats" />
<img width="49%" src="https://github-readme-stats-eight-theta.vercel.app/api/top-langs/?username=rakshittrivedi&layout=compact&theme=transparent&hide_border=true&title_color=52E0D0&text_color=C9D1D9" alt="Top Languages" />

<br/>

<img width="72%" src="https://streak-stats.demolab.com?user=rakshittrivedi&theme=transparent&hide_border=true&ring=52E0D0&fire=52E0D0&currStreakLabel=52E0D0&sideLabels=C9D1D9&dates=8B949E" alt="GitHub Streak Stats" />

<br/>

<img width="96%" src="https://github-readme-activity-graph.vercel.app/graph?username=rakshittrivedi&bg_color=070B10&color=8BA9B4&line=00D4C0&point=52E0D0&area=true&area_color=0B343C&hide_border=true&custom_title=Contribution%20Telemetry" alt="GitHub Contribution Graph" />

<br/>

<img width="88%" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=rakshittrivedi&theme=transparent" alt="GitHub Profile Summary" />

</div>

<img src="./assets/additional-assets/divider-pulse.svg" width="100%" alt="" />

## `07` / LET'S CONNECT

<div align="center">

Open to **AI/ML research collaborations**, **engineering opportunities**, **hackathon teams**, and conversations about intelligent systems or ambitious products.

<br/>

<a href="https://github.com/rakshittrivedi"><img src="https://img.shields.io/badge/GITHUB-0C232A?style=for-the-badge&logo=github&logoColor=52E0D0" alt="GitHub"/></a>&nbsp;
<a href="https://www.linkedin.com/in/rakshit-trivedi-794b9234b"><img src="https://img.shields.io/badge/LINKEDIN-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>&nbsp;
<a href="https://portfolio-taupe-rho-67.vercel.app"><img src="https://img.shields.io/badge/PORTFOLIO-00BFA6?style=for-the-badge&logo=vercel&logoColor=07111A" alt="Portfolio"/></a>&nbsp;
<a href="mailto:rakshittrivedi106@gmail.com"><img src="https://img.shields.io/badge/EMAIL-161B22?style=for-the-badge&logo=gmail&logoColor=52E0D0" alt="Email"/></a>

<br/><br/>

<img src="./assets/additional-assets/footer-banner.svg" width="100%" alt="RAKSHIT.exe — CODE | RESEARCH | INNOVATE | ACHIEVE" />

</div>
