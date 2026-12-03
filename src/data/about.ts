import type { Lang } from '../i18n/ui';

/** Sobre mí: versión pública del perfil (perfil profesional v1.1.1, §2, §6, §10, §12 y §13). */

export interface Stage {
  role: Record<Lang, string>;
  dates: Record<Lang, string>;
  what: Record<Lang, string>;
  wins?: Record<Lang, string[]>;
}

export const aboutCopy = {
  es: {
    title: 'Sobre mí',
    h1: 'Nueve años en la misma agencia y cinco puestos distintos.',
    intro: [
      'Antes de EPA hice marketing BTL, y me chocaba que nadie supiera si algo funcionaba: se seguía haciendo porque siempre se había hecho. Quería algo que se pudiera medir, así que me fui a digital. Entré a EPA.Digital en 2017 como ejecutivo de cuentas.',
      'Lo primero que automaticé fueron mis reportes, en lo que entonces se llamaba Google Data Studio, porque odiaba repetirme en cada presentación. Luego quise automatizar las OET y la carga de anuncios y no pude. Estaba muy por encima de lo que sabía hacer, y eso me desesperaba.',
      'Una mañana, un boletín de PPC Hero contaba cómo alguien había usado R y una regresión lineal para reasignar presupuesto. Descargué RStudio pensando que sería algo como AdWords Editor, y a los dos minutos vi que era un lenguaje de programación con estadística incluida. Lo aprendí en las tardes. El CEO de la agencia me decía que lo estaba haciendo de la forma más difícil posible; no le hice caso.',
      'Ese gusto por el camino difícil también me costó. Llegué a juntas con matrices de correlación que el cliente no sabía leer, y tuve que aprender a explicar los datos en su idioma. Años después, cuando salió ChatGPT, lo usé primero para algo que no había podido resolver con modelos de NLP: los copies. Luego vi que también servía para programar, y desde entonces me dedico a eso.',
      'Hoy trabajo como AI & Automation Lead en EPA.Digital, una agencia de unas 200 personas. Dirijo a un desarrollador, soy co-dueño técnico de Osaka (nuestro servidor MCP de medios) y product owner de herramientas internas como Einstein y la Librería de Prompts. Después del trabajo construyo sistemas con agentes; algunos están en este portafolio.',
      'Mis proyectos personales los trabajo en Claude Code y Claude Design. Lo que más me entretiene es el diseño conceptual, rebotar ideas con el modelo para definir qué funciones entran y armar agentes que cooperen entre sí. Al desarrollarlos por mi cuenta aprendí a construir una aplicación completa sin depender de otros equipos, usándola yo primero para resolver mis propias necesidades antes de pasarla a usuarios beta.',
      'Lo que sigo trabajando: el orden al implementar (por eso hice Fundamentum), hablar menos rápido cuando explico ideas largas y hablar inglés: lo leo y lo escribo a diario en el trabajo, pero casi no he tenido que presentar en él.',
      'Fuera del trabajo me gusta viajar, por México y fuera. Viví un tiempo en Baja California Sur y soy fan de los viajes por carretera y off-road. Veo mucha serie de HBO, como Succession y The Wire, Los Simpson y toda la ciencia ficción que pueda.',
    ],
    storyTitle: 'Cómo llegué aquí',
    expTitle: 'Todo en EPA.Digital, desde 2017',
    employer: 'EPA.Digital · Ciudad de México · julio 2017 – hoy',
    skillsTitle: 'Con qué trabajo',
    skillsNote: 'Solo lo que tiene un proyecto que lo respalde.',
    eduTitle: 'Educación, certificaciones e idiomas',
    langLabel: 'Idiomas',
    certLabel: 'Certificaciones',
    degreeLabel: 'Licenciatura',
    ctaTitle: '¿Hablamos?',
    ctaBody: 'Me interesan los roles de Applied AI y AI Engineer en CDMX, híbrido o remoto, con un equipo propositivo que avance sin esperar a que le digan qué hacer.',
  },
  en: {
    title: 'About',
    h1: 'Nine years at the same agency, five different jobs.',
    intro: [
      'Before EPA I worked in below-the-line marketing, and it bugged me that nobody knew whether anything worked: things kept happening because they always had. I wanted something I could measure, so I moved to digital. I joined EPA.Digital in 2017 as an account executive.',
      'The first thing I automated was my reporting, in what was then called Google Data Studio, because I hated repeating myself in every presentation. Then I tried to automate insertion orders and ad uploads and couldn’t. It was way beyond what I knew how to do, and that drove me crazy.',
      'One morning a PPC Hero newsletter described someone using R and a linear regression to reallocate budget. I downloaded RStudio thinking it would be like AdWords Editor, and two minutes later realized it was a programming language with statistics built in. I learned it in the afternoons. The agency’s CEO kept telling me I was doing it the hardest way possible; I didn’t listen.',
      'That taste for the hard way cost me too. I showed up to client meetings with correlation matrices nobody could read, and had to learn to explain data in the client’s terms. Years later, when ChatGPT came out, I first used it for something I’d failed to solve with NLP models: ad copy. Then I saw it could also write code, and that’s what I’ve done since.',
      'Today I work as AI & Automation Lead at EPA.Digital, an agency of about 200 people. I lead one developer, I’m co-technical owner of Osaka (our media MCP server) and product owner of internal tools such as Einstein and the Prompt Library. After work I build agent systems; some are in this portfolio.',
      'I work on my personal projects in Claude Code and Claude Design. What I enjoy most is the concept design: bouncing ideas off the model to decide which features go in and building agents that work together. Building them on my own taught me to ship a complete app without depending on other teams, using it first for my own needs before handing it to beta users.',
      'What I’m still working on: order when I build (that’s why I made Fundamentum), slowing down when I explain long ideas, and spoken English: I read and write it daily at work, but I’ve rarely had to present in it.',
      'Outside work I like to travel, around Mexico and abroad. I lived in Baja California Sur for a while and I’m a big fan of road trips and off-road driving. I watch a lot of HBO, like Succession and The Wire, The Simpsons, and all the science fiction I can.',
    ],
    storyTitle: 'How I got here',
    expTitle: 'All at EPA.Digital, since 2017',
    employer: 'EPA.Digital · Mexico City · July 2017 – present',
    skillsTitle: 'What I work with',
    skillsNote: 'Only what a project backs up.',
    eduTitle: 'Education, certifications and languages',
    langLabel: 'Languages',
    certLabel: 'Certifications',
    degreeLabel: 'Degree',
    ctaTitle: 'Shall we talk?',
    ctaBody: 'I’m interested in Applied AI and AI Engineer roles in Mexico City, hybrid or remote, with a proactive team that moves without waiting to be told what to do.',
  },
};

export const stages: Stage[] = [
  {
    role: { es: 'AI & Automation Lead', en: 'AI & Automation Lead' },
    dates: { es: 'sep 2024 – hoy', en: 'Sep 2024 – present' },
    what: {
      es: 'En la agencia me encargo de diseñar y operar las herramientas de IA para los equipos de cuentas. Dirijo a un desarrollador, soy product owner de Einstein y la Librería de Prompts, y apoyo a Desarrollo, Medición y Ciencia de Datos cuando necesitan integrar modelos sobre Google Cloud.',
      en: 'At the agency I design and run the AI tools for account teams. I lead one developer, I’m product owner of Einstein and the Prompt Library, and I support Development, Measurement and Data Science when they need to integrate models on Google Cloud.',
    },
    wins: {
      es: [
        'Osaka, el servidor MCP de medios: desarrollé la primera versión en 2025 y hoy soy co-dueño técnico de la versión en Cloud Run. Conecta seis plataformas (Google Ads, Meta, GA4, TikTok, Bing y DV360) con Claude vía OAuth, y lideré el diagnóstico de calidad sobre 484 conversaciones reales.',
        'Librería de Prompts: diseñé y programé una app en Next.js, Firestore y Cloud Run para dejar de guardar prompts en chats individuales. Desde que abrió en noviembre de 2025, 190 personas de la agencia han usado o copiado sus 44 recursos publicados.',
        'Product owner de Einstein, la base de conocimiento con RAG y conector MCP de la agencia: definí la arquitectura y simplifiqué los permisos para compartir notas.',
        'Hopper: portal de QA para dashboards. Antes cada ronda dependía de llamadas y un Excel casi vacío; construí un flujo en Next.js con Gemini que valida el contexto contra datos reales y abre issues priorizados en GitHub.',
        'Co-desarrollé el dashboard y el ETL de SKU con despliegue en Cloud Run. En un cliente de retail, estimo que redujo la revisión diaria de un día entero a unos 30 minutos.',
        'Creé el marketplace interno de plugins de Claude Code: fijé un stack cerrado para dashboards, convenciones de BigQuery, despliegue a Cloud Run y guardrails de seguridad.',
        'Cursos internos de prompting, AI Fluency y «Dashboards con Claude Code», y curso de GEO en la Universidad Panamericana.',
      ],
      en: [
        'Osaka, the media MCP server: I built the first version in 2025 and I’m now co-technical owner of the Cloud Run version. It connects six platforms (Google Ads, Meta, GA4, TikTok, Bing and DV360) to Claude through OAuth, and I led the quality diagnosis over 484 real conversations.',
        'Prompt Library: I designed and coded an app on Next.js, Firestore and Cloud Run so prompts would stop living in individual chats. Since it opened in November 2025, 190 people at the agency have used or copied its 44 published resources.',
        'Product owner of Einstein, the agency’s RAG knowledge base with an MCP connector: I set the architecture and simplified permissions for sharing notes.',
        'Hopper: a QA portal for dashboards. Every round used to depend on calls and a nearly empty spreadsheet; I built a flow on Next.js with Gemini that checks the context against real data and opens prioritized GitHub issues.',
        'I co-developed the SKU dashboard and ETL, deployed on Cloud Run. For a retail client, I estimate it cut the daily review from a full day to about 30 minutes.',
        'I created the internal Claude Code plugin marketplace: a fixed stack for dashboards, BigQuery conventions, Cloud Run deployment and security guardrails.',
        'Internal courses on prompting, AI Fluency and “Dashboards with Claude Code”, plus a GEO course at Universidad Panamericana.',
      ],
    },
  },
  {
    role: { es: 'Gerente de Datos', en: 'Data Manager' },
    dates: { es: 'sep 2020 – sep 2024', en: 'Sep 2020 – Sep 2024' },
    what: {
      es: 'Uno de los gerentes del área de datos. Trabajé en la base de datos central, la reportería automatizada, los análisis para clientes y herramientas internas.',
      en: 'One of the managers in the data area. I worked on the central database, automated reporting, client analyses and internal tools.',
    },
    wins: {
      es: [
        'Diseñé en BigQuery la base de datos central de medios y un add-on de Sheets para consultarla. Colaboré con Apps Script y Cloud Functions en el reemplazo interno de Supermetrics que dio pie a Pitágoras.',
        'Benchmarks por medio y tipo de campaña, y bots de Slack con los KPIs diarios de las cuentas de e-commerce.',
        'Armé una plantilla en R y Quarto para estandarizar reportes a clientes: auditorías de UX móvil, estudios de precios y clustering de productos en Performance Max validados con GA4.',
        'Automatización de medios: scripts de Google Ads y un optimizador de keywords con aprobación humana en Sheets.',
        'Exploración de Marketing Mix Modeling con Robyn y pronósticos con Prophet.',
      ],
      en: [
        'Designed the central media database on BigQuery and a Sheets add-on to query it. Helped build, with Apps Script and Cloud Functions, the in-house Supermetrics replacement that led to Pitágoras.',
        'Benchmarks by channel and campaign type, and Slack bots with daily KPIs for e-commerce accounts.',
        'Built an R and Quarto template to standardize client reports: mobile UX audits, price studies and Performance Max product clustering validated with GA4.',
        'Media automation: Google Ads scripts and a keyword optimizer with human approval in Sheets.',
        'Explored Marketing Mix Modeling with Robyn and forecasting with Prophet.',
      ],
    },
  },
  {
    role: { es: 'CRO & Data Analytics Lead', en: 'CRO & Data Analytics Lead' },
    dates: { es: 'ene 2019 – sep 2020', en: 'Jan 2019 – Sep 2020' },
    what: {
      es: 'Armé el programa de optimización de conversión con un equipo de tres personas: UX, desarrollo y análisis. Evaluábamos embudos en Google Analytics y corríamos pruebas A/B abriendo las hipótesis al equipo. Luego pasé a trabajar con la Dirección de Marketing automatizando reportes con R y Google Sheets, camino que llevó a la gerencia de datos.',
      en: 'I set up the conversion optimization program with a team of three: UX, development and analysis. We evaluated funnels in Google Analytics and ran A/B tests with the hypotheses open to the team. Then I moved on to work with the Marketing Director automating reports with R and Google Sheets, the path that led to the data manager role.',
    },
  },
  {
    role: { es: 'Analista de marketing digital', en: 'Digital marketing analyst' },
    dates: { es: 'sep 2018 – dic 2018', en: 'Sep 2018 – Dec 2018' },
    what: {
      es: 'Análisis con Google Analytics y R, que aprendí por mi cuenta, scripts de Google Ads y automatización de reportes.',
      en: 'Analysis with Google Analytics and R, which I taught myself, Google Ads scripts and report automation.',
    },
  },
  {
    role: { es: 'Ejecutivo de cuentas', en: 'Account executive' },
    dates: { es: 'jul 2017 – sep 2018', en: 'Jul 2017 – Sep 2018' },
    what: {
      es: 'Llevaba la relación con los clientes de campañas en Google, Facebook y Bing: llamadas, ajustes, copies con sus rondas de correcciones y OET hechas a mano. Ahí automaticé mis primeros reportes en Google Data Studio.',
      en: 'I handled client relationships for campaigns on Google, Facebook and Bing: calls, tweaks, ad copy with its rounds of revisions and insertion orders done by hand. That’s where I automated my first reports in Google Data Studio.',
    },
  },
];

export const skills: { name: Record<Lang, string>; items: string[] }[] = [
  { name: { es: 'IA y agentes', en: 'AI and agents' }, items: ['MCP', 'Claude · Anthropic SDK', 'Claude Code', 'Prompt engineering', 'Gemini · Vertex AI · ADK', 'LangGraph', 'RAG', 'Evals · guardrails', 'OpenAI SDK'] },
  { name: { es: 'Datos', en: 'Data' }, items: ['SQL · BigQuery', 'ETL', 'Python', 'Looker Studio', 'Firestore', 'GA4 · Google Ads · Meta · TikTok · DV360', 'R · Quarto', 'PostgreSQL'] },
  { name: { es: 'Desarrollo y nube', en: 'Engineering and cloud' }, items: ['TypeScript · Node', 'Next.js · React', 'Cloud Run', 'Cloud Functions · Scheduler', 'Apps Script', 'Terraform', 'pytest · vitest'] },
];

export const education = {
  degree: {
    es: 'Licenciatura en Administración · UNAM, Facultad de Contaduría y Administración · titulado en 2016',
    en: 'B.A. in Business Administration · UNAM, School of Accounting and Administration · graduated 2016',
  },
  certs: [
    { es: 'Launching into Machine Learning · Google · 2024', en: 'Launching into Machine Learning · Google · 2024' },
    { es: 'Prompt Design in Vertex AI · Google · 2024', en: 'Prompt Design in Vertex AI · Google · 2024' },
    { es: 'Data Analyst with Python · DataCamp · 2022', en: 'Data Analyst with Python · DataCamp · 2022' },
  ],
  langs: [
    { es: 'Español · nativo', en: 'Spanish · native' },
    { es: 'Inglés · intermedio alto (B2): lo leo y escribo a diario; hablarlo es lo que practico', en: 'English · upper intermediate (B2): I read and write it daily; speaking is what I practice' },
  ],
};
