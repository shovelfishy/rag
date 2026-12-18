"use client";

import { useEffect, useRef, useState } from "react";
import { ArrowRight, ArrowUpRight, Layers, LoaderCircle } from "lucide-react";
import Comparison, { Markdown, type Result } from "./comparison";

const serverError = "Couldn't reach the RAG service. Check that FastAPI is running on port 8000 and try again.";

type ExampleGroup = { title: string; questions: string[] };

function Examples({ onSelect }: { onSelect: (question: string) => void }) {
  const [groups, setGroups] = useState<ExampleGroup[]>([]);
  const [selected, setSelected] = useState(0);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    const controller = new AbortController();
    fetch("/api/examples", { signal: controller.signal })
      .then(async (response) => {
        if (!response.ok) throw new Error();
        const data = await response.json();
        setGroups(data.groups ?? [{ title: "Theory of Computation", questions: data.questions }]);
      })
      .catch(() => {
        if (!controller.signal.aborted) setFailed(true);
      });
    return () => controller.abort();
  }, []);

  if (failed) return <p className="mt-3.75 text-danger" role="alert">{serverError}</p>;
  if (!groups.length) return null;
  return (
    <section className="mt-6.5 desktop:mt-9.5" aria-label="Example questions">
      <div className="mb-3 flex flex-col gap-3 desktop:flex-row desktop:items-center desktop:justify-between">
        <h2>Try an example</h2>
        <div role="group" aria-label="Example sets" className="grid grid-cols-2 gap-1 rounded-xl bg-[#e9efeb] p-1 desktop:flex">
          {groups.map(({ title, questions }, index) => (
            <button
              key={title}
              aria-pressed={selected === index}
              className="flex items-center justify-center gap-1.5 rounded-lg px-2 py-2 text-sm font-medium hover:text-brand aria-pressed:bg-white aria-pressed:text-brand aria-pressed:shadow-sm desktop:px-3"
              onClick={() => setSelected(index)}
            >
              <span className="text-balance wrap-anywhere">{title}</span>
              <span className="text-xs text-muted tabular-nums">{questions.length}</span>
            </button>
          ))}
        </div>
      </div>
      {groups[selected].questions.map((question) => (
        <button
          key={question}
          className="flex w-full items-center justify-between gap-3 border-t border-line px-1 py-3.75 text-left text-ui text-[#334940] last:border-b hover:bg-[#f0f6f1] hover:text-brand desktop:gap-6"
          onClick={() => onSelect(question)}
        >
          <Markdown text={question.replace(/^Question: /, "")} />
          <ArrowUpRight className="shrink-0 text-brand" size={18} aria-hidden="true" />
        </button>
      ))}
    </section>
  );
}

export default function Home() {
  const input = useRef<HTMLTextAreaElement>(null);
  const [question, setQuestion] = useState("");
  const [result, setResult] = useState<Result | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  function changeQuestion(value: string) {
    setQuestion(value);
    setError("");
    setResult(null);
  }

  function selectQuestion(value: string) {
    changeQuestion(value);
    input.current?.focus();
    input.current?.scrollIntoView({ block: "nearest" });
  }

  async function compare() {
    if (!question.trim() || loading) return;
    setLoading(true);
    setError("");
    setResult(null);
    try {
      const response = await fetch("/api/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: question.trim() }),
      });
      const data = await response.json();
      if (!response.ok) {
        setError(typeof data.detail === "string" ? data.detail : "Check your question and try again.");
        return;
      }
      setResult(data);
    } catch {
      setError(serverError);
    } finally {
      setLoading(false);
    }
  }

  return (
    <>
      <header className="border-b border-line py-4 desktop:py-5">
        <div className="mx-auto flex w-[92%] max-w-question items-center gap-1.5 text-[17px] font-bold tracking-display desktop:gap-2.5 desktop:text-xl/body">
          <Layers className="text-brand" size={25} strokeWidth={2.3} aria-hidden="true" />
          RAG Explorer
        </div>
      </header>
      <main className="mx-auto w-[92%] max-w-page pt-[clamp(32px,6vh,66px)] pb-20">
        <div className="mx-auto max-w-question">
          <h1 className="font-serif text-[clamp(36px,4vw,48px)] leading-[1.1] font-medium tracking-display">
            Compare answers
          </h1>
          <p className="mt-2.5 text-ui text-muted desktop:text-base/body">
            Compare GPT’s answers with and without retrieval. RAG searches both the Theory of Computation textbook and the Minerva HC Guide.
          </p>
          <form
            className="mt-5 rounded-[17px] border border-[#c9d6d0] bg-white p-3.5 shadow-composer focus-within:border-brand focus-within:shadow-none focus-within:ring-3 focus-within:ring-brand/7 desktop:mt-6.75 desktop:p-5"
            onSubmit={(event) => {
              event.preventDefault();
              compare();
            }}
          >
            <textarea
              className="block min-h-[6em] w-full resize-y outline-none placeholder:text-[#687b73] desktop:min-h-[4.5em] desktop:text-[17px]"
              ref={input}
              aria-label="Question"
              placeholder="Ask about a theorem, a worked example, or a Minerva HC…"
              rows={3}
              maxLength={2000}
              value={question}
              readOnly={loading}
              onChange={(event) => changeQuestion(event.target.value)}
              onKeyDown={(event) => {
                if (event.key === "Enter" && (event.metaKey || event.ctrlKey)) {
                  event.preventDefault();
                  compare();
                }
              }}
            />
            <button
              type="submit"
              className="mt-3 ml-auto flex items-center gap-2.5 rounded-[10px] bg-brand px-4.5 py-2.5 text-ui font-semibold text-white enabled:hover:bg-[#095544] disabled:cursor-default disabled:bg-[#607c74]"
              aria-keyshortcuts="Control+Enter Meta+Enter"
              title="Compare (⌘ or Ctrl + Enter)"
              disabled={!question.trim() || loading}
            >
              {loading
                ? <><LoaderCircle className="motion-safe:animate-spin" size={18} aria-hidden="true" />Comparing…</>
                : <>Compare<ArrowRight size={18} aria-hidden="true" /></>}
            </button>
          </form>
          {error && <p className="mt-3.75 text-danger" role="alert">{error}</p>}
          {loading && (
            <p className="mt-2.5 text-muted" role="status">Retrieving passages and generating both answers…</p>
          )}
          <div hidden={loading || !!result || !!error}>
            <Examples onSelect={selectQuestion} />
          </div>
        </div>
        {result && <Comparison result={result} />}
      </main>
    </>
  );
}
