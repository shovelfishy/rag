import { ArrowUpRight, BookOpen, ChevronDown, Clock3, Cpu } from "lucide-react";
import { memo } from "react";
import ReactMarkdown from "react-markdown";
import rehypeKatex from "rehype-katex";
import remarkGfm from "remark-gfm";
import remarkMath from "remark-math";

interface Source {
  similarity_rank: number;
  id: number;
  score: number;
  text: string;
  document: string;
  section: string | null;
  course: string | null;
  handbook_url: string | null;
  page_start: number | null;
  page_end: number | null;
  neighbor_of: number | null;
}

export interface Result {
  question: string;
  rag_answer: string;
  plain_answer: string;
  sources: Source[];
  timings_ms: { retrieval: number; rag: number; plain: number };
}

// remark-math expects dollar delimiters. Keep code samples literal.
function normalizeMath(text: string) {
  const delimiters = /```[\s\S]*?```|`[^`\n]+`|\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]|\$\$([\s\S]*?)\$\$/g;
  return text.replace(delimiters, (match, inline, display, dollars) => {
    if (inline !== undefined) return "$" + inline.trim() + "$";
    const block = display ?? dollars;
    if (block !== undefined) return "\n\n$$\n" + block.trim() + "\n$$\n\n";
    return match;
  });
}

export const Markdown = memo(function Markdown({ text, className = "" }: { text: string; className?: string }) {
  return (
    <div className={`markdown min-w-0 wrap-anywhere ${className}`}>
      <ReactMarkdown
        remarkPlugins={[remarkGfm, remarkMath]}
        rehypePlugins={[rehypeKatex]}
        skipHtml
        components={{ img: () => null }}
      >
        {normalizeMath(text)}
      </ReactMarkdown>
    </div>
  );
});

function elapsed(ms: number) {
  return ms < 1000 ? Math.round(ms) + " ms" : (ms / 1000).toFixed(2) + " s";
}

function Answer({ text, ms, rag = false }: { text: string; ms: number; rag?: boolean }) {
  const Icon = rag ? BookOpen : Cpu;
  const colors = rag ? "bg-[#e8f3ed] text-[#145341]" : "bg-[#f1f3f6] text-[#33465c]";

  return (
    <article className="rounded-card border border-line bg-white">
      <header className={`flex items-center justify-between gap-2.5 rounded-t-card border-b border-line p-4 desktop:px-5.5 ${colors}`}>
        <h2 className="flex items-center gap-2.5">
          <Icon size={20} aria-hidden="true" />
          {rag ? "RAG" : "Without RAG"}
        </h2>
        <span className="flex items-center gap-1.5 text-sm/body text-muted tabular-nums">
          <Clock3 size={14} aria-hidden="true" />
          {elapsed(ms)}
        </span>
      </header>
      <Markdown className="p-4 leading-[1.7] text-[#24322f] desktop:p-5.5" text={text} />
    </article>
  );
}

function pageRange(source: Source) {
  const { page_start: first, page_end: last } = source;
  if (!first) return "Front matter";
  return last && first !== last ? `Pages ${first}–${last}` : `Page ${first}`;
}

function Passage({ source }: { source: Source }) {
  const isGuide = source.section != null;
  return (
    <details className="group border-t border-line last:border-b">
      <summary className="grid list-none grid-cols-[38px_minmax(0,1fr)_18px] items-center gap-x-2 gap-y-1.25 px-1 py-4 text-sm/body group-open:text-brand hover:text-brand desktop:grid-cols-[46px_minmax(0,1fr)_minmax(165px,0.7fr)_auto_18px] desktop:gap-3 desktop:text-base/body [&::-webkit-details-marker]:hidden">
        <span className="font-semibold text-brand" title="Rank by cosine similarity">#{source.similarity_rank}</span>
        <span className="wrap-anywhere">
          <strong>{isGuide ? source.section || "Introduction" : pageRange(source)}</strong>
          <span className="block text-xs/body text-muted desktop:text-sm/body">
            {isGuide ? "Minerva HC Guide" : "Theory of Computation"}
            {source.course && ` · ${source.course}`}
          </span>
        </span>
        <span className="text-xs/body text-muted tabular-nums max-desktop:col-[2/-1] max-desktop:row-start-2 desktop:text-sm/body">
          Chunk {source.id}
          {source.neighbor_of != null && ` · ${isGuide ? "Related" : "Adjacent"} to chunk ${source.neighbor_of}`}
        </span>
        <span className="text-xs/body text-muted tabular-nums max-desktop:col-[2/-1] desktop:text-sm/body">
          Similarity {source.score.toFixed(3)}
        </span>
        <ChevronDown className="group-open:rotate-180 max-desktop:col-start-3 max-desktop:row-start-1" size={17} aria-hidden="true" />
      </summary>
      <div className="pr-2 pb-6 pl-1 desktop:pl-13">
        {source.handbook_url?.startsWith("https://my.minerva.edu/") && (
          <a
            href={source.handbook_url}
            target="_blank"
            rel="noopener noreferrer"
            className="mb-3 inline-flex items-center gap-1 text-sm font-medium text-brand underline underline-offset-3"
          >
            Open in the Living HC Handbook
            <ArrowUpRight size={15} aria-hidden="true" />
          </a>
        )}
        <div className="max-w-[88ch] font-serif leading-[1.7] wrap-anywhere whitespace-pre-wrap">{source.text}</div>
      </div>
    </details>
  );
}

export default function Comparison({ result }: { result: Result }) {
  const { rag_answer, plain_answer, sources, timings_ms } = result;
  return (
    <section className="mt-6.5 space-y-6.5 desktop:mt-9.5 desktop:space-y-9.5" aria-label="Comparison">
      <div className="grid grid-cols-1 gap-5 desktop:grid-cols-2">
        <Answer rag text={rag_answer} ms={timings_ms.rag} />
        <Answer text={plain_answer} ms={timings_ms.plain} />
      </div>
      <div>
        <div className="mb-3 flex flex-wrap items-center justify-between gap-x-3 gap-y-1 desktop:flex-nowrap desktop:gap-2.5">
          <h2>Retrieved passages ({sources.length})</h2>
          <span className="text-sm/body text-muted tabular-nums">
            Retrieval took {elapsed(timings_ms.retrieval)}
          </span>
        </div>
        {sources.map((source) => <Passage source={source} key={source.id} />)}
      </div>
    </section>
  );
}
