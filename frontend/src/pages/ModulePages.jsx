
import React, { useEffect, useState } from "react";
import { jsPDF } from "jspdf";

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL ||
  "https://passguard-api-np77.onrender.com";
   
// ==========================================
// SHARED MODULE LAYOUT
// ==========================================

function ModuleLayout({ icon, category, title, description, children }) {
  return (
    <main className="module-page">
      <div className="module-page-breadcrumb">
        PASSGUARD <span>›</span> {category}
      </div>

      <section className="module-page-header">
        <div className="module-page-icon">{icon}</div>
        <div className="module-page-header-content">
          <span className="section-eyebrow">{category}</span>
          <h1>{title}</h1>
          <p>{description}</p>
        </div>
      </section>

      {children}

      <section className="module-info-section">
        <div className="module-info-card">
          <span className="module-info-icon">🛡️</span>
          <div>
            <h3>Security focused</h3>
            <p>Designed to support safer digital security practices.</p>
          </div>
        </div>

        <div className="module-info-card">
          <span className="module-info-icon">⚡</span>
          <div>
            <h3>PASSGUARD tools</h3>
            <p>Part of your integrated PASSGUARD security platform.</p>
          </div>
        </div>
      </section>
    </main>
  );
}

// ==========================================
// 01. PASSWORD ANALYZER
// ==========================================

export function Analyzer() {
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function analyzePassword(event) {
    event.preventDefault();

    setError("");
    setResult(null);

    if (!password.trim()) {
      setError("Please enter a password to analyze.");
      return;
    }

    setLoading(true);

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/analyze-password`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Accept: "application/json",
          },
          body: JSON.stringify({ password }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Password analysis failed.");
      }

      setResult(data.analysis);

sessionStorage.setItem(
  "passguard_latest_report",
  JSON.stringify({
    analysis: data.analysis,
    generatedAt: new Date().toISOString(),
  })
);
    } catch (err) {
      setError(
        err.message === "Failed to fetch"
          ? "Cannot connect to PASSGUARD backend. Make sure FastAPI is running on port 8001."
          : err.message
      );
    } finally {
      setLoading(false);
    }
  }

  const strengthColor = {
    "Very Weak": "#e05252",
    Weak: "#e58a43",
    Medium: "#d5a331",
    Strong: "#269c72",
    "Very Strong": "#269c72",
  };

  const formatLabel = (key) =>
    key.replaceAll("_", " ").replace(/\b\w/g, (letter) =>
      letter.toUpperCase()
    );

  return (
    <ModuleLayout
      icon="🔍"
      category="PASSWORD SECURITY"
      title="Password Analyzer"
      description="Evaluate password strength, identify weaknesses, and understand how to improve your password security."
    >
      <section className="module-workspace analyzer-workspace">

        <div className="workspace-heading">
          <div>
            <span className="section-eyebrow">SECURITY ENGINE / 01</span>
            <h2>Analyze your password</h2>
            <p className="analyzer-intro">
              Run a security assessment using the PASSGUARD analysis engine.
            </p>
          </div>

          <span className="workspace-status">
            <span className="status-dot"></span>
            API Connected
          </span>
        </div>

        <div className="analyzer-input-panel">
          <div className="analyzer-input-heading">
            <div>
              <h3>Password assessment</h3>
              <p>Enter a password to evaluate its strength.</p>
            </div>
            <span className="analyzer-step">STEP 01</span>
          </div>

          <form onSubmit={analyzePassword} className="analyzer-form">
            <label htmlFor="password-input">Your password</label>

            <div className="password-input-wrapper">
              <input
                id="password-input"
                type={showPassword ? "text" : "password"}
                value={password}
                onChange={(event) => setPassword(event.target.value)}
                placeholder="Enter password for security analysis"
                autoComplete="off"
              />

              <button
                type="button"
                className="password-visibility"
                onClick={() => setShowPassword(!showPassword)}
                aria-label={showPassword ? "Hide password" : "Show password"}
              >
                {showPassword ? "Hide" : "Show"}
              </button>
            </div>

            <p className="analyzer-privacy">
              🔒 Your password is sent to your local PASSGUARD backend for
              analysis. Do not use a real account password for testing.
            </p>

            <button type="submit" disabled={loading}>
              {loading ? "Analyzing password..." : "Run Security Analysis →"}
            </button>
          </form>
        </div>

        {error && (
          <div className="analyzer-error" role="alert">
            ⚠️ {error}
          </div>
        )}

        {result && (
          <section className="analyzer-result">

            <div className="analyzer-result-header">
              <div>
                <span className="section-eyebrow">ASSESSMENT COMPLETE</span>
                <h2>Security assessment</h2>
                <p>Your password analysis results are ready.</p>
              </div>

              <span className="analyzer-complete">✓ Completed</span>
            </div>

            <div className="analyzer-overview">
              <div className="analyzer-strength-card">
                <span className="analyzer-card-label">PASSWORD STRENGTH</span>

                <h2 style={{
                  color: strengthColor[result.strength] || "var(--primary)"
                }}>
                  {result.strength}
                </h2>

                <div className="strength-progress">
                  <div
                    className="strength-progress-fill"
                    style={{
                      width: `${((result.score + 1) / 5) * 100}%`,
                      background: strengthColor[result.strength] || "var(--primary)"
                    }}
                  ></div>
                </div>

                <p>
                  Strength level: {result.score} out of 4
                </p>
              </div>

              <div className="analyzer-summary-card">
                <span className="analyzer-card-label">SECURITY SUMMARY</span>
                <strong>{Object.values(result.checks).filter(Boolean).length}
                  /{Object.keys(result.checks).length}
                </strong>
                <p>Security checks passed</p>
                <span className="summary-indicator">
                  {result.common_password_detected
                    ? "Common password detected"
                    : "Common password check clear"}
                </span>
              </div>
            </div>

            <div className="analyzer-section-heading">
              <div>
                <span className="section-eyebrow">DETAILED ASSESSMENT</span>
                <h3>Security checks</h3>
              </div>
              <span>{Object.keys(result.checks).length} checks</span>
            </div>

            <div className="analyzer-checks">
              {Object.entries(result.checks).map(([key, passed]) => (
                <div className="analyzer-check" key={key}>
                  <span className={`check-indicator ${passed ? "passed" : "failed"}`}>
                    {passed ? "✓" : "✕"}
                  </span>
                  <span>{formatLabel(key)}</span>
                  <strong>{passed ? "Passed" : "Failed"}</strong>
                </div>
              ))}
            </div>

            {result.common_password_detected && (
              <div className="analyzer-warning">
                <strong>⚠ Common password detected</strong>
                <p>
                  This password appears in commonly used passwords.
                  Choose a more unique password.
                </p>
              </div>
            )}

            <div className="analyzer-suggestions">
              <div className="analyzer-section-heading">
                <div>
                  <span className="section-eyebrow">IMPROVEMENT PLAN</span>
                  <h3>Recommendations</h3>
                </div>
              </div>

              {result.suggestions?.length > 0 ? (
                <ul>
                  {result.suggestions.map((suggestion, index) => (
                    <li key={index}>
                      <span>→</span>
                      {suggestion}
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="analyzer-success-message">
                  ✓ No additional recommendations. All detected checks passed.
                </p>
              )}
            </div>
          </section>
        )}
      </section>
    </ModuleLayout>
  );
}

// ==========================================
// 02. PASSWORD GENERATOR
// ==========================================


export function Generator() {
  const [length, setLength] = useState(16);
  const [useUppercase, setUseUppercase] = useState(true);
  const [useLowercase, setUseLowercase] = useState(true);
  const [useNumbers, setUseNumbers] = useState(true);
  const [useSymbols, setUseSymbols] = useState(true);
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [copied, setCopied] = useState(false);

  async function generatePassword() {
    setError("");
    setPassword("");
    setCopied(false);

    if (!useUppercase && !useLowercase && !useNumbers && !useSymbols) {
      setError("Please select at least one character type.");
      return;
    }

    setLoading(true);

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/generate-password`,
   
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Accept: "application/json",
          },
          body: JSON.stringify({
            length,
            use_uppercase: useUppercase,
            use_lowercase: useLowercase,
            use_numbers: useNumbers,
            use_symbols: useSymbols,
          }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          typeof data.detail === "string"
            ? data.detail
            : "Password generation failed."
        );
      }

      setPassword(data.password);
    } catch (err) {
      setError(
        err.message === "Failed to fetch"
          ? "Cannot connect to PASSGUARD backend. Check that FastAPI is running on port 8001."
          : err.message
      );
    } finally {
      setLoading(false);
    }
  }

  async function copyPassword() {
    if (!password) return;

    try {
      await navigator.clipboard.writeText(password);
      setCopied(true);
    } catch {
      setError("Unable to copy. Please copy the password manually.");
    }
  }

  return (
    <ModuleLayout
      icon="🔑"
      category="SECURITY TOOLS"
      title="Password Generator"
      description="Create strong and unique passwords using secure random generation."
    >
      <section className="module-workspace generator-workspace">
        <div className="workspace-heading">
          <div>
            <span className="section-eyebrow">SECURITY ENGINE / 02</span>
            <h2>Create a secure password</h2>
            <p>Customize your password and generate it securely.</p>
          </div>
          <span className="workspace-status">
            <span className="status-dot"></span>
            API Connected
          </span>
        </div>

        <div className="generator-panel">
          <div className="analyzer-input-heading">
            <div>
              <h3>Password configuration</h3>
              <p>Choose your preferred password settings.</p>
            </div>
            <span className="analyzer-step">STEP 01</span>
          </div>

          <div className="generator-length">
            <div className="generator-option-heading">
              <label htmlFor="password-length">Password length</label>
              <strong>{length} characters</strong>
            </div>

            <input
              id="password-length"
              type="range"
              min="8"
              max="64"
              value={length}
              onChange={(event) => setLength(Number(event.target.value))}
            />

            <div className="generator-range-labels">
              <span>8 characters</span>
              <span>64 characters</span>
            </div>
          </div>

          <div className="generator-options">
            <h3>Character types</h3>

            <label className="generator-option">
              <input type="checkbox" checked={useUppercase}
                onChange={(event) => setUseUppercase(event.target.checked)} />
              <span><strong>Uppercase letters</strong><small>A–Z</small></span>
            </label>

            <label className="generator-option">
              <input type="checkbox" checked={useLowercase}
                onChange={(event) => setUseLowercase(event.target.checked)} />
              <span><strong>Lowercase letters</strong><small>a–z</small></span>
            </label>

            <label className="generator-option">
              <input type="checkbox" checked={useNumbers}
                onChange={(event) => setUseNumbers(event.target.checked)} />
              <span><strong>Numbers</strong><small>0–9</small></span>
            </label>

            <label className="generator-option">
              <input type="checkbox" checked={useSymbols}
                onChange={(event) => setUseSymbols(event.target.checked)} />
              <span><strong>Symbols</strong><small>! @ # $ % &amp; *</small></span>
            </label>
          </div>

          <button type="button" onClick={generatePassword}
            disabled={loading} className="generator-button">
            {loading ? "Generating..." : "Generate Secure Password →"}
          </button>
        </div>

        {error && (
          <div className="analyzer-error" role="alert">⚠️ {error}</div>
        )}

        {password && (
          <div className="generator-result">
            <span className="section-eyebrow">GENERATION COMPLETE</span>
            <h3>Your secure password</h3>

            <div className="generator-password-display">
              <code>{password}</code>
              <button type="button" onClick={copyPassword}>
                {copied ? "✓ Copied" : "Copy"}
              </button>
            </div>

            <p>
              <span className="status-dot"></span>
              {password.length} characters generated successfully.
            </p>

            <button type="button" className="generator-button"
              onClick={generatePassword} disabled={loading}>
              Generate Another Password ↻
            </button>
          </div>
        )}

        <p className="analyzer-privacy">
          🔒 Passwords are generated by your local PASSGUARD backend.
          Avoid sharing generated passwords or using test passwords for real accounts.
        </p>
      </section>
    </ModuleLayout>
  );
}


// ==========================================
// 03. SECURE VAULT
// ==========================================


export function Vault() {
  const API = API_BASE_URL;

  const [configured, setConfigured] = useState(null);
  const [masterPassword, setMasterPassword] = useState("");
  const [confirmation, setConfirmation] = useState("");
  const [unlocked, setUnlocked] = useState(false);
  const [credentials, setCredentials] = useState([]);
  const [loading, setLoading] = useState(true);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");
  const [showMasterPassword, setShowMasterPassword] = useState(false);
  const [showPasswords, setShowPasswords] = useState({});
  const [editingIndex, setEditingIndex] = useState(null);

  const [form, setForm] = useState({
    website: "",
    username: "",
    password: "",
    notes: "",
  });

  // Check whether the vault has been configured.
  useEffect(() => {
    checkVaultStatus();
  }, []);

  async function checkVaultStatus() {
    try {
      setLoading(true);
      const response = await fetch(`${API}/api/vault/status`);
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Unable to check vault status.");
      }

      setConfigured(data.configured);
    } catch (err) {
      setError(err.message || "Cannot connect to PASSGUARD backend.");
    } finally {
      setLoading(false);
    }
  }

  // Create a new vault.
  async function handleSetup(event) {
    event.preventDefault();
    setError("");
    setNotice("");

    if (masterPassword !== confirmation) {
      setError("Master passwords do not match.");
      return;
    }

    try {
      setBusy(true);

      const response = await fetch(`${API}/api/vault/setup`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          master_password: masterPassword,
          confirmation: confirmation,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Vault setup failed.");
      }

      setConfigured(true);
      setConfirmation("");
      setNotice("Vault created successfully. Please unlock it.");
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  }

  // Retrieve credentials after verifying the master password.
  async function loadCredentials(password) {
    const response = await fetch(
      `${API}/api/vault/credentials/list`,
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ master_password: password }),
      }
    );

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Unable to load credentials.");
    }

    setCredentials(data.credentials || []);
  }

  // Unlock the vault.
  async function handleUnlock(event) {
    event.preventDefault();
    setError("");
    setNotice("");

    try {
      setBusy(true);

      const response = await fetch(`${API}/api/vault/unlock`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          master_password: masterPassword,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Incorrect master password.");
      }

      await loadCredentials(masterPassword);
      setUnlocked(true);
      setNotice("Vault unlocked successfully.");
    } catch (err) {
      setError(err.message);
      setUnlocked(false);
    } finally {
      setBusy(false);
    }
  }

  function resetCredentialForm() {
    setForm({
      website: "",
      username: "",
      password: "",
      notes: "",
    });
    setEditingIndex(null);
  }

  function handleFormChange(event) {
    const { name, value } = event.target;

    setForm((previous) => ({
      ...previous,
      [name]: value,
    }));
  }

  // Add or update a credential.
  async function handleSaveCredential(event) {
    event.preventDefault();
    setError("");
    setNotice("");

    if (!form.website.trim() || !form.username.trim() || !form.password) {
      setError("Website, username and password are required.");
      return;
    }

    try {
      setBusy(true);

      const isEditing = editingIndex !== null;

      const url = isEditing
        ? `${API}/api/vault/credentials/${editingIndex}`
        : `${API}/api/vault/credentials`;

      const response = await fetch(url, {
        method: isEditing ? "PUT" : "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          ...form,
          master_password: masterPassword,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Unable to save credential.");
      }

      await loadCredentials(masterPassword);

      setNotice(
        isEditing
          ? "Credential updated successfully."
          : "Credential added successfully."
      );

      resetCredentialForm();
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  }

  function startEditing(index) {
    const credential = credentials[index];

    setForm({
      website: credential.website || "",
      username: credential.username || "",
      password: credential.password || "",
      notes: credential.notes || "",
    });

    setEditingIndex(index);
    setError("");
    setNotice("");
  }

  // Delete a credential.
  async function handleDelete(index) {
    const confirmed = window.confirm(
      "Are you sure you want to delete this credential?"
    );

    if (!confirmed) return;

    setError("");
    setNotice("");

    try {
      setBusy(true);

      const response = await fetch(
        `${API}/api/vault/credentials/${index}`,
        {
          method: "DELETE",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            master_password: masterPassword,
          }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Unable to delete credential.");
      }

      await loadCredentials(masterPassword);

      if (editingIndex === index) {
        resetCredentialForm();
      }

      setNotice("Credential deleted successfully.");
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  }

  
async function copyText(value) {
  if (!value) {
    setError("Nothing to copy.");
    return;
  }

  try {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(String(value));
      setNotice("Copied to clipboard.");
      setError("");
      return;
    }
  } catch {
    // Try fallback.
  }

  const textArea = document.createElement("textarea");
  textArea.value = String(value);
  textArea.style.position = "fixed";
  textArea.style.opacity = "0";

  document.body.appendChild(textArea);
  textArea.focus();
  textArea.select();

  let copied = false;

  try {
    copied = document.execCommand("copy");
  } catch {
    copied = false;
  }

  document.body.removeChild(textArea);

  if (copied) {
    setNotice("Copied to clipboard.");
    setError("");
  } else {
    setError("Unable to copy. Please copy manually.");
  }
}

  

  // Lock the vault and clear sensitive information from component state.
  function handleLock() {
    setUnlocked(false);
    setMasterPassword("");
    setConfirmation("");
    setCredentials([]);
    setShowPasswords({});
    resetCredentialForm();
    setNotice("Vault locked successfully.");
    setError("");
  }

  return (
    <ModuleLayout
      icon="🔐"
      category="CREDENTIAL MANAGEMENT"
      title="Secure Vault"
      description="Organize and protect your credentials with encrypted storage."
    >
      <section className="module-workspace">

        {loading ? (
          <p>Checking your secure vault...</p>
        ) : error && configured === null ? (
          <div>
            <p className="vault-error">{error}</p>
            <button type="button" onClick={checkVaultStatus}>
              Retry connection
            </button>
          </div>
        ) : !configured ? (
          <div className="vault-auth-panel">
            <div className="vault-heading">
              <span>🛡️</span>
              <h2>Create your secure vault</h2>
              <p>Choose a strong master password to protect your credentials.</p>
            </div>

            <form onSubmit={handleSetup} className="vault-form">
              <label>Master password</label>
              <input
                type={showMasterPassword ? "text" : "password"}
                value={masterPassword}
                onChange={(e) => setMasterPassword(e.target.value)}
                placeholder="Create master password"
                autoComplete="new-password"
                required
              />

              <label>Confirm master password</label>
              <input
                type={showMasterPassword ? "text" : "password"}
                value={confirmation}
                onChange={(e) => setConfirmation(e.target.value)}
                placeholder="Confirm master password"
                autoComplete="new-password"
                required
              />

              <label className="vault-checkbox">
                <input
                  type="checkbox"
                  checked={showMasterPassword}
                  onChange={(e) =>
                    setShowMasterPassword(e.target.checked)
                  }
                />
                Show passwords
              </label>

              <button type="submit" disabled={busy}>
                {busy ? "Creating vault..." : "Create secure vault"}
              </button>
            </form>
          </div>
        ) : !unlocked ? (
          <div className="vault-auth-panel">
            <div className="vault-heading">
              <span>🔒</span>
              <h2>Unlock your vault</h2>
              <p>Enter your master password to access your credentials.</p>
            </div>

            <form onSubmit={handleUnlock} className="vault-form">
              <label>Master password</label>

              <input
                type="password"
                value={masterPassword}
                onChange={(e) => setMasterPassword(e.target.value)}
                placeholder="Enter master password"
                autoComplete="current-password"
                required
              />

              <button type="submit" disabled={busy}>
                {busy ? "Unlocking..." : "Unlock vault"}
              </button>
            </form>
          </div>
        ) : (
          <div className="vault-dashboard">

            <div className="vault-topbar">
              <div>
                <h2>My Secure Vault</h2>
                <p>
                  {credentials.length} saved credential
                  {credentials.length !== 1 ? "s" : ""}
                </p>
              </div>

              <button
                type="button"
                className="vault-lock-button"
                onClick={handleLock}
              >
                🔒 Lock vault
              </button>
            </div>

            <div className="vault-content-grid">

              <form
                className="vault-form vault-credential-form"
                onSubmit={handleSaveCredential}
              >
                <h3>
                  {editingIndex !== null
                    ? "Edit credential"
                    : "Add a credential"}
                </h3>

                <label>Website / Service</label>
                <input
                  name="website"
                  value={form.website}
                  onChange={handleFormChange}
                  placeholder="e.g. github.com"
                  required
                />

                <label>Username / Email</label>
                <input
                  name="username"
                  value={form.username}
                  onChange={handleFormChange}
                  placeholder="Enter username"
                  required
                />

                <label>Password</label>
                <input
                  name="password"
                  type="password"
                  value={form.password}
                  onChange={handleFormChange}
                  placeholder="Enter account password"
                  autoComplete="new-password"
                  required
                />

                <label>Notes (optional)</label>
                <textarea
                  name="notes"
                  value={form.notes}
                  onChange={handleFormChange}
                  placeholder="Additional notes..."
                  rows="3"
                />

                <button type="submit" disabled={busy}>
                  {busy
                    ? "Saving..."
                    : editingIndex !== null
                    ? "Update credential"
                    : "Save credential"}
                </button>

                {editingIndex !== null && (
                  <button
                    type="button"
                    className="vault-secondary-button"
                    onClick={resetCredentialForm}
                  >
                    Cancel editing
                  </button>
                )}
              </form>

              <div className="vault-credentials">
                <h3>Saved credentials</h3>

                {credentials.length === 0 ? (
                  <div className="vault-empty">
                    <span>📭</span>
                    <h4>Your vault is empty</h4>
                    <p>Add your first credential using the form.</p>
                  </div>
                ) : (
                  credentials.map((credential, index) => (
                    <article
                      className="vault-credential-card"
                      key={index}
                    >
                      <div className="vault-credential-header">
                        <div>
                          <h4>{credential.website}</h4>
                          <p>{credential.username}</p>
                        </div>

                        <span>🔐</span>
                      </div>

                      <div className="vault-password-row">
                        <span>
                          {showPasswords[index]
                            ? credential.password
                            : "••••••••••••"}
                        </span>

                        <button
                          type="button"
                          onClick={() =>
                            setShowPasswords((previous) => ({
                              ...previous,
                              [index]: !previous[index],
                            }))
                          }
                        >
                          {showPasswords[index] ? "Hide" : "Show"}
                        </button>
                      </div>

                      {credential.notes && (
                        <p className="vault-notes">
                          {credential.notes}
                        </p>
                      )}

                      <div className="vault-card-actions">
                        <button
                          type="button"
                          onClick={() => copyText(credential.username)}
                        >
                          Copy username
                        </button>

                        <button
                          type="button"
                          onClick={() => copyText(credential.password)}
                        >
                          Copy password
                        </button>

                        <button
                          type="button"
                          onClick={() => startEditing(index)}
                        >
                          Edit
                        </button>

                        <button
                          type="button"
                          onClick={() => handleDelete(index)}
                          disabled={busy}
                        >
                          Delete
                        </button>
                      </div>
                    </article>
                  ))
                )}
              </div>
            </div>
          </div>
        )}

        {error && (
          <p className="vault-error" role="alert">
            {error}
          </p>
        )}

        {notice && (
          <p className="vault-notice" role="status">
            {notice}
          </p>
        )}

      </section>
    </ModuleLayout>
  );
}


// ==========================================
// 04. SECURITY REPORTS
// ==========================================


export function Reports() {
  const [report, setReport] = useState(null);

  useEffect(() => {
    const savedReport = sessionStorage.getItem("passguard_latest_report");

    if (savedReport) {
      try {
        setReport(JSON.parse(savedReport));
      } catch {
        setReport(null);
      }
    }
  }, []);

  function downloadReport() {
    if (!report?.analysis) return;

    const analysis = report.analysis;
    const doc = new jsPDF();

    const pageWidth = doc.internal.pageSize.getWidth();
    const margin = 20;
    const contentWidth = pageWidth - margin * 2;
    let y = 25;

    function addText(text, size = 11, style = "normal") {
      doc.setFont("helvetica", style);
      doc.setFontSize(size);

      const lines = doc.splitTextToSize(
        String(text),
        contentWidth
      );

      if (y + lines.length * 7 > 275) {
        doc.addPage();
        y = 25;
      }

      doc.text(lines, margin, y);
      y += lines.length * 7 + 3;
    }

    doc.setFont("helvetica", "bold");
    doc.setFontSize(22);
    doc.text("PASSGUARD", margin, y);
    y += 10;

    addText("PASSWORD SECURITY REPORT", 13, "bold");
    addText(
      `Generated: ${new Date(
        report.generatedAt
      ).toLocaleString()}`,
      10
    );

    y += 5;
    addText("SECURITY OVERVIEW", 14, "bold");
    addText(`Password Strength: ${analysis.strength || "Not available"}`);
    addText(`Security Score: ${analysis.score ?? "Not available"} / 4`);
    addText(
      `Common Password Detected: ${
        analysis.common_password_detected ? "Yes" : "No"
      }`
    );

    y += 5;
    addText("SECURITY CHECKS", 14, "bold");

    if (analysis.checks && typeof analysis.checks === "object") {
      Object.entries(analysis.checks).forEach(([check, passed]) => {
        const label = check
          .replace(/_/g, " ")
          .replace(/\b\w/g, (letter) => letter.toUpperCase());

        addText(`${label}: ${passed ? "Passed" : "Not passed"}`);
      });
    } else {
      addText("No security check details available.");
    }

    y += 5;
    addText("RECOMMENDATIONS", 14, "bold");

    if (Array.isArray(analysis.suggestions) && analysis.suggestions.length) {
      analysis.suggestions.forEach((suggestion, index) => {
        addText(`${index + 1}. ${suggestion}`);
      });
    } else {
      addText("No additional recommendations available.");
    }

    y += 10;
    addText(
      "Note: This report does not contain or store your actual password.",
      9
    );

    doc.save("PASSGUARD-Security-Report.pdf");
  }

  return (
    <ModuleLayout
      icon="📊"
      category="SECURITY INSIGHTS"
      title="Security Reports"
      description="Review your password security results and generate detailed reports."
    >
      <section className="module-workspace">
        <h2>Security Reports</h2>

        {report ? (
          <>
            <p>Your latest password analysis is ready for reporting.</p>

            <div className="report-summary">
              <div>
                <span>Security strength</span>
                <strong>{report.analysis?.strength || "Unavailable"}</strong>
              </div>

              <div>
                <span>Security score</span>
                <strong>{report.analysis?.score ?? "—"} / 4</strong>
              </div>

              <div>
                <span>Report generated</span>
                <strong>
                  {new Date(report.generatedAt).toLocaleString()}
                </strong>
              </div>
            </div>

            <button
              type="button"
              className="primary-button"
              onClick={downloadReport}
            >
              Download PDF Report
            </button>
          </>
        ) : (
          <div className="report-empty">
            <h3>No security report available</h3>
            <p>
              Go to Password Analyzer and analyze a password first.
              Your latest analysis will appear here.
            </p>
          </div>
        )}
      </section>
    </ModuleLayout>
  );
}



 // ==========================================
 // 05. AI SECURITY ASSISTANT
 // ==========================================

export function AIAssistant() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const suggestions = [
    "What is phishing?",
    "How can I secure my Wi-Fi network?",
    "Explain two-factor authentication.",
    "What is cloud security?"
  ];

  async function sendMessage(text = question) {
    const message = text.trim();

    if (!message || loading) return;

    setMessages((previous) => [
      ...previous,
      {
        role: "user",
        content: message
      }
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/ai-assistant`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            question: message
          })
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || "Unable to get an AI response."
        );
      }

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: data.answer
        }
      ]);

    } catch (error) {
      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: `Sorry, I couldn't generate a response. ${error.message}`
        }
      ]);
    } finally {
      setLoading(false);
    }
  }

  function clearChat() {
    if (loading) return;
    setMessages([]);
  }

  return (
    <ModuleLayout
      icon="🤖"
      category="AI ASSISTANCE"
      title="AI Security Assistant"
      description="Explore cybersecurity concepts and get guidance from your AI assistant."
    >
      <section className="module-workspace ai-assistant">

        <div className="ai-header">
          <div>
            <h2>AI Security Assistant</h2>
            <p>
              Your cybersecurity learning companion.
              Ask questions and explore security concepts.
            </p>
          </div>

          <span className="ai-status">
            <span></span>
            {loading ? "Thinking..." : "Assistant ready"}
          </span>
        </div>

        <div className="ai-chat-window">

          {messages.length === 0 ? (
            <div className="ai-welcome">
              <div className="ai-welcome-icon">🤖</div>

              <h3>How can I help you today?</h3>

              <p>
                Ask me about cybersecurity, password safety,
                network security, or cloud protection.
              </p>

              <div className="ai-suggestions">
                {suggestions.map((item, index) => (
                  <button
                    key={index}
                    type="button"
                    disabled={loading}
                    onClick={() => sendMessage(item)}
                  >
                    {item}
                  </button>
                ))}
              </div>
            </div>
          ) : (
            <div className="ai-messages">
              {messages.map((message, index) => (
                <div
                  key={index}
                  className={`ai-message ${message.role}`}
                >
                  <span className="ai-message-avatar">
                    {message.role === "user" ? "👤" : "🤖"}
                  </span>

                  <div className="ai-message-content">
                    <strong>
                      {message.role === "user" ? "You" : "PASSGUARD AI"}
                    </strong>
                    <p style={{ whiteSpace: "pre-wrap" }}>
                      {message.content}
                    </p>
                  </div>
                </div>
              ))}

              {loading && (
                <div className="ai-message assistant">
                  <span className="ai-message-avatar">🤖</span>
                  <div className="ai-message-content">
                    <strong>PASSGUARD AI</strong>
                    <p>Thinking... Please wait.</p>
                  </div>
                </div>
              )}
            </div>
          )}

        </div>

        <form
          className="ai-input-area"
          onSubmit={(event) => {
            event.preventDefault();
            sendMessage();
          }}
        >
          <input
            type="text"
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
            placeholder="Ask a cybersecurity question..."
            disabled={loading}
          />

          <button
            type="submit"
            disabled={!question.trim() || loading}
          >
            {loading ? "Sending..." : "Send →"}
          </button>
        </form>

        {messages.length > 0 && (
          <button
            type="button"
            className="ai-clear-button"
            onClick={clearChat}
            disabled={loading}
          >
            Clear conversation
          </button>
        )}

        <p className="ai-disclaimer">
          AI-generated information may require verification.
          Never share passwords or confidential information.
        </p>

      </section>
    </ModuleLayout>
  );
}




// ==========================================
// 06. SECURITY CENTER
// ==========================================

export function About() {
  const securityTopics = [
    {
      icon: "🔑",
      title: "Password Security",
      description:
        "Create strong, unique passwords for every account. Avoid predictable words and never reuse passwords.",
      tips: [
        "Use at least 12–16 characters.",
        "Combine letters, numbers, and symbols.",
        "Use a password manager to store credentials.",
      ],
    },
    {
      icon: "🔐",
      title: "Multi-Factor Authentication",
      description:
        "Add another layer of protection to your accounts beyond just a password.",
      tips: [
        "Enable MFA wherever available.",
        "Prefer authenticator apps or passkeys.",
        "Never share verification codes.",
      ],
    },
    {
      icon: "🌐",
      title: "Safe Browsing",
      description:
        "Browse responsibly and protect yourself from malicious websites and online scams.",
      tips: [
        "Check website URLs before logging in.",
        "Avoid suspicious links and downloads.",
        "Keep your browser updated.",
      ],
    },
    {
      icon: "📧",
      title: "Phishing Awareness",
      description:
        "Recognize fraudulent emails and messages designed to steal sensitive information.",
      tips: [
        "Verify unexpected messages.",
        "Check sender addresses carefully.",
        "Never share passwords through email.",
      ],
    },
    {
      icon: "☁️",
      title: "Cloud Security",
      description:
        "Protect cloud accounts, stored information, and online infrastructure.",
      tips: [
        "Apply least-privilege access.",
        "Enable encryption for sensitive data.",
        "Review cloud permissions regularly.",
      ],
    },
    {
      icon: "🔄",
      title: "Regular Security Updates",
      description:
        "Keep your devices and applications protected against known security vulnerabilities.",
      tips: [
        "Install security updates promptly.",
        "Update operating systems and apps.",
        "Remove software you no longer use.",
      ],
    },
  ];

  return (
    <ModuleLayout
      icon="🛡️"
      category="LEARN & EXPLORE"
      title="Security Center"
      description="Understand cybersecurity fundamentals and build safer digital habits."
    >
      <section className="module-workspace">
        <div className="security-center-intro">
          <h2>Your Digital Security Guide</h2>
          <p>
            Explore essential cybersecurity practices to protect your
            accounts, personal information, and digital identity.
          </p>
        </div>

        <div className="security-topic-grid">
          {securityTopics.map((topic, index) => (
            <article className="security-topic-card" key={topic.title}>
              <div className="security-topic-icon">{topic.icon}</div>

              <span className="security-topic-number">
                TOPIC 0{index + 1}
              </span>

              <h3>{topic.title}</h3>
              <p>{topic.description}</p>

              <div className="security-topic-tips">
                <strong>Best Practices</strong>
                <ul>
                  {topic.tips.map((tip) => (
                    <li key={tip}>{tip}</li>
                  ))}
                </ul>
              </div>
            </article>
          ))}
        </div>

        <div className="security-center-footer">
          <h3>Stay Secure. Stay Informed.</h3>
          <p>
            Good cybersecurity starts with small, consistent habits.
            Make security a part of your everyday digital life.
          </p>
        </div>
      </section>
    </ModuleLayout>
  );
}
