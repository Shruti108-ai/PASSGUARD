
import { useState } from "react";
import passguardBg from "./assets/passguard-bg.jpg";
import {
  BrowserRouter,
  Routes,
  Route,
  Link,
  useLocation,
  useNavigate,
} from "react-router-dom";

import {
  Analyzer,
  Generator,
  Vault,
  Reports,
  AIAssistant,
  About,
} from "./pages/ModulePages.jsx";
import "./App.css";

const modules = [
  {
    number: "01",
    icon: "🔍",
    title: "Password Analyzer",
    description: "Evaluate password strength, identify weaknesses, and improve your digital security.",
    category: "PASSWORD SECURITY",
    path: "/analyzer",
    color: "blue",
  },
  {
    number: "02",
    icon: "🔑",
    title: "Password Generator",
    description: "Generate strong, unique passwords using secure random generation.",
    category: "SECURITY TOOLS",
    path: "/generator",
    color: "purple",
  },
  {
    number: "03",
    icon: "🔐",
    title: "Secure Vault",
    description: "Organize and protect credentials inside your encrypted password vault.",
    category: "CREDENTIAL MANAGEMENT",
    path: "/vault",
    color: "green",
  },
  {
    number: "04",
    icon: "📊",
    title: "Security Reports",
    description: "Review password security results and generate detailed reports.",
    category: "SECURITY INSIGHTS",
    path: "/reports",
    color: "orange",
  },
  {
    number: "05",
    icon: "🤖",
    title: "AI Security Assistant",
    description: "Explore security concepts and get guidance from your AI assistant.",
    category: "AI ASSISTANCE",
    path: "/assistant",
    color: "pink",
  },
  {
    number: "06",
    icon: "🛡️",
    title: "Security Center",
    description: "Understand PASSGUARD and essential security practices.",
    category: "LEARN & EXPLORE",
    path: "/about",
    color: "cyan",
  },
];

function Navigation({ darkMode, setDarkMode }) {
  const location = useLocation();
  const navigate = useNavigate();

const handleExplore = () => {
  if (location.pathname !== "/") {
    navigate("/#modules");
    return;
  }

  document.getElementById("modules")?.scrollIntoView({
    behavior: "smooth",
    block: "start",
  });
};

  const navItems = [
  { label: "Home", path: "/" },
  { label: "Explore", path: "/#modules" },
  { label: "About", path: "/about" },
];

  return (
    <header className="topbar">
      <Link className="brand" to="/">
        PASS<span>GUARD</span>
        <small>SECURITY PLATFORM</small>
      </Link>

        
<nav className="navigation">
  {navItems.map((item) => (
    item.label === "Explore" ? (
      <button
        key={item.label}
        className="nav-link nav-button"
        onClick={handleExplore}
      >
        {item.label}
      </button>
    ) : (
      <Link
        key={item.label}
        className={`nav-link ${
          location.pathname === item.path ? "active" : ""
        }`}
        to={item.path}
      >
        {item.label}
      </Link>
    )
  ))}
</nav>

      <div className="header-actions">
        <button
          className="theme-toggle"
          onClick={() => setDarkMode(!darkMode)}
        >
          {darkMode ? "☀️ Light" : "🌙 Dark"}
        </button>
        <div className="profile-avatar">PG</div>
      </div>
    </header>
  );
}

function Home() {
  const [search, setSearch] = useState("");

  const filteredModules = modules.filter((module) =>
    `${module.title} ${module.description} ${module.category}`
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  return (
    <main id="home">
      <section
  className="welcome-section"
  style={{
    backgroundImage: `linear-gradient(rgba(5, 15, 35, 0.72), rgba(5, 15, 35, 0.82)), url(${passguardBg})`,
    backgroundSize: "cover",
    backgroundPosition: "center",
    backgroundRepeat: "no-repeat",
  }}
>
        <div className="welcome-content">
          <div className="eyebrow">
            <span className="status-dot"></span>
            YOUR PERSONAL SECURITY CENTER
          </div>

          <h1>
            Take control of
            <br />
            your <span>digital security.</span>
          </h1>

          <p>
            Discover powerful tools to analyze passwords, secure your
            credentials, and strengthen your digital identity.
          </p>

          <a className="primary-button" href="#modules">
            Explore security tools <span>→</span>
          </a>
        </div>

        <div className="welcome-visual">
          <div className="visual-circle circle-one"></div>
          <div className="visual-circle circle-two"></div>
          <div className="shield-visual">🛡️</div>
          <div className="visual-label">
            <span className="visual-check">✓</span>
            Security starts here
          </div>
        </div>
      </section>

      <section className="stats-section">
        <div className="stat-item">
          <span className="stat-icon">🧰</span>
          <div><strong>06</strong><span>Security modules</span></div>
        </div>
        <div className="stat-item">
          <span className="stat-icon">🔒</span>
          <div><strong>AES-GCM</strong><span>Vault encryption</span></div>
        </div>
        <div className="stat-item">
          <span className="stat-icon">⚡</span>
          <div><strong>AI</strong><span>Smart assistance</span></div>
        </div>
        <div className="stat-item">
          <span className="stat-icon">📄</span>
          <div><strong>PDF</strong><span>Security reports</span></div>
        </div>
      </section>

      <section className="modules-section" id="modules">
        <div className="section-heading">
          <div>
            <span className="section-eyebrow">YOUR SECURITY TOOLKIT</span>
            <h2>Explore PASSGUARD</h2>
            <p>Everything you need to manage your digital security.</p>
          </div>

          <div className="search-box">
            <span>⌕</span>
            <input
              type="search"
              placeholder="Search security tools"
              value={search}
              onChange={(event) => setSearch(event.target.value)}
            />
          </div>
        </div>

        <div className="module-grid">
          {filteredModules.map((module) => (
            <article className="module-card" key={module.number}>
              <div className={`module-icon ${module.color}`}>
                {module.icon}
              </div>

              <span className="module-category">{module.category}</span>
              <h3>{module.title}</h3>
              <p>{module.description}</p>

              <Link className="module-action" to={module.path}>
                Explore module <span>→</span>
              </Link>
            </article>
          ))}
        </div>

        {filteredModules.length === 0 && (
          <div className="empty-state">
            No security modules match your search.
          </div>
        )}
      </section>

      <section className="bottom-banner">
        <div>
          <span className="section-eyebrow">STAY SECURITY AWARE</span>
          <h2>Your digital identity deserves protection.</h2>
          <p>Build better security habits with PASSGUARD's integrated tools.</p>
        </div>
        <span className="banner-icon">🔐</span>
      </section>

      <footer className="footer">
        <strong>PASSGUARD</strong>
        <span>Protect • Manage • Secure</span>
        <span>© 2026 PASSGUARD</span>
      </footer>
    </main>
  );
}

function AppLayout() {
  const [darkMode, setDarkMode] = useState(false);

  return (
    <div className={`app ${darkMode ? "dark-theme" : "light-theme"}`}>
      <Navigation darkMode={darkMode} setDarkMode={setDarkMode} />

      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/analyzer" element={<Analyzer />} />
        <Route path="/generator" element={<Generator />} />
        <Route path="/vault" element={<Vault />} />
        <Route path="/reports" element={<Reports />} />
        <Route path="/assistant" element={<AIAssistant />} />
        <Route path="/about" element={<About />} />
        <Route path="*" element={<Home />} />
      </Routes>
    </div>
  );
}

function App() {
  return (
    <BrowserRouter>
      <AppLayout />
    </BrowserRouter>
  );
}

export default App;
