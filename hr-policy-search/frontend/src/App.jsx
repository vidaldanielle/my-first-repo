import { useEffect, useState } from "react";
import Header from "./components/Header";
import PolicyCard from "./components/PolicyCard";
import "./App.css";

const API_URL = import.meta.env.VITE_API_URL ?? "http://127.0.0.1:8000";

function App() {
  const [query, setQuery] = useState("");
  const [policies, setPolicies] = useState([]);
  const [status, setStatus] = useState("loading");

  useEffect(() => {
    const controller = new AbortController();

    async function loadPolicies() {
      setStatus("loading");
      try {
        const params = new URLSearchParams({ q: query });
        const response = await fetch(`${API_URL}/policies?${params}`, {
          signal: controller.signal,
        });

        if (!response.ok) {
          throw new Error(`Server error: ${response.status}`);
        }

        const data = await response.json();
        setPolicies(data);
        setStatus("success");
      } catch (error) {
        if (error.name === "AbortError") return;
        setStatus("error");
      }
    }

    const timer = setTimeout(loadPolicies, 300);

    return () => {
      clearTimeout(timer);
      controller.abort();
    };
  }, [query]);

  return (
    <main className="app">
      <Header count={status === "success" ? policies.length : null} />

      <div className="search-row">
        <input
          type="text"
          className="search-box"
          placeholder="Hanapin ang polisiya..."
          aria-label="Hanapin ang polisiya"
          value={query}
          onChange={(event) => setQuery(event.target.value)}
        />
        <button type="button" onClick={() => setQuery("")}>
          Burahin
        </button>
      </div>

      {status === "loading" && <p className="message">Naghahanap...</p>}

      {status === "error" && (
        <p className="message error">
          Hindi maabot ang server. Siguraduhing tumatakbo ang API at subukan ulit.
        </p>
      )}

      {status === "success" && policies.length === 0 && (
        <p className="message">Walang nahanap na polisiya.</p>
      )}

      {status === "success" && policies.length > 0 && (
        <ul className="policy-list">
          {policies.map((policy) => (
            <PolicyCard
              key={policy.id}
              title={policy.title}
              category={policy.category}
              effectiveDate={policy.effective_date}
            />
          ))}
        </ul>
      )}
    </main>
  );
}

export default App;