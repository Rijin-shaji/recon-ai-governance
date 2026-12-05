
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import useReconStore from "./store";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const { question, setQuestion } = useReconStore();
  const queryClient = useQueryClient();

  const historyQuery = useQuery({
    queryKey: ["history"],
    queryFn: async () => {
      const response = await fetch(`${API_URL}/history`);

      if (!response.ok) {
        throw new Error("Could not load history");
      }

      return response.json();
    },
  });

  const askMutation = useMutation({
    mutationFn: async (userQuestion) => {
      const response = await fetch(`${API_URL}/ask`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ question: userQuestion }),
      });

      if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || "Something went wrong");
      }

      return response.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["history"] });
    },
  });

  const handleAsk = () => {
    if (!question.trim()) return;
    askMutation.mutate(question.trim());
  };

  const result = askMutation.data;

  return (
    <div className="app">
      <header className="header">
        <h1>Recon</h1>
        <p>Northwind AI Governance Assistant</p>
      </header>

      <main className="container">
        <section className="card">
          <h2>Ask Recon</h2>
          <p>Check your question against Northwind company policies.</p>

          <textarea
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Can I deploy to production on Friday if CI has passed?"
            rows={4}
          />

          <button onClick={handleAsk} disabled={askMutation.isPending}>
            {askMutation.isPending ? "Checking..." : "Ask Recon"}
          </button>

          {askMutation.isError && (
            <p className="error">{askMutation.error.message}</p>
          )}
        </section>

        <section className="card">
          <h2>Recon Result</h2>

          {!result && <p>Your risk assessment will appear here.</p>}

          {result && (
            <div>
              <p>
  <strong>Status:</strong> {result.status}
</p>

<p>
  <strong>Risk Level:</strong>{" "}
  <span className={`status ${result.risk_level?.toLowerCase()}`}>
    {result.risk_level}
  </span>
</p>

<p>
  <strong>Approval Status:</strong>{" "}
  <span className="status">
    {result.approval_status}
  </span>
</p>

              <h3>Final Message</h3>
              <p>{result.final_message}</p>

              <h3>Next Steps</h3>
              <ul>
                {result.next_steps?.map((step, index) => (
                  <li key={index}>{step}</li>
                ))}
              </ul>

              <h3>Policy Sources</h3>
              <ul>
                {result.policy_sources?.map((source) => (
                  <li key={source}>{source}</li>
                ))}
              </ul>
            </div>
          )}
        </section>

        <section className="card">
          <h2>Recent History</h2>

          {historyQuery.isLoading && <p>Loading history...</p>}

          {historyQuery.isError && (
            <p className="error">{historyQuery.error.message}</p>
          )}

          {historyQuery.data?.length === 0 && (
            <p>No previous questions found.</p>
          )}

          {historyQuery.data?.map((item) => (
            <div className="history-item" key={item.id}>
              <p><strong>Question:</strong> {item.question}</p>
              <p><strong>Status:</strong> {item.status}</p>
              <p><strong>Risk:</strong> {item.risk_level}</p>
              <p><strong>Approval:</strong> {item.approval_status}</p>
              <small>{new Date(item.created_at).toLocaleString()}</small>
            </div>
          ))}
        </section>
      </main>
    </div>
  );
}

export default App;
