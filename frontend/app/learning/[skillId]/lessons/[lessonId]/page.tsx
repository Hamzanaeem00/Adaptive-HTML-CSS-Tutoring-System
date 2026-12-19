
"use client";

import { Suspense, useEffect, useState } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import ReactMarkdown, { Components } from "react-markdown";
import remarkGfm from "remark-gfm";
import rehypeHighlight from "rehype-highlight";
import {
  ArrowLeft,
  BookOpen,
  Loader2,
  AlertCircle,
  Clock,
  Copy,
  Check,
  Code2,
  Lightbulb,
  GraduationCap,
} from "lucide-react";

import { getLesson, Lesson } from "@/lib/api";
import { ReactNode, isValidElement } from "react";

function CodeCopyBlock({ children }: { children: ReactNode }) {
  const [copied, setCopied] = useState(false);

  const codeText = isValidElement<{ children?: ReactNode }>(children)
    ? String(children.props.children ?? "").replace(/\n$/, "")
    : String(children ?? "");

  async function copyCode() {
    try {
      await navigator.clipboard.writeText(codeText);
      setCopied(true);
      window.setTimeout(() => setCopied(false), 2000);
    } catch {
      setCopied(false);
    }
  }

  return (
    <div className="my-6 overflow-hidden rounded-xl border border-slate-700 bg-[#0d1117] shadow-sm">
      <div className="flex items-center justify-between border-b border-slate-700 bg-[#161b22] px-4 py-3">
        <div className="flex items-center gap-2 text-xs font-medium text-slate-300">
          <Code2 size={15} />
          Code example
        </div>

        <button
          onClick={copyCode}
          className="flex items-center gap-2 rounded-lg px-3 py-1.5 text-xs font-medium text-slate-300 transition hover:bg-slate-700 hover:text-white"
        >
          {copied ? <Check size={14} /> : <Copy size={14} />}
          {copied ? "Copied" : "Copy code"}
        </button>
      </div>

      <pre className="overflow-x-auto p-5 text-sm leading-7">
        {children}
      </pre>
    </div>
  );
}

const markdownComponents: Components = {
  h1: ({ children }) => (
    <h1 className="mb-5 mt-10 text-3xl font-bold tracking-tight text-slate-900">
      {children}
    </h1>
  ),

  h2: ({ children }) => (
    <h2 className="mb-4 mt-10 border-b border-slate-200 pb-3 text-2xl font-bold text-slate-900">
      {children}
    </h2>
  ),

  h3: ({ children }) => (
    <h3 className="mb-3 mt-7 text-xl font-bold text-slate-800">
      {children}
    </h3>
  ),

  p: ({ children }) => (
    <p className="my-4 text-[15px] leading-8 text-slate-600">
      {children}
    </p>
  ),

  ul: ({ children }) => (
    <ul className="my-5 list-disc space-y-3 pl-7 text-[15px] leading-7 text-slate-600 marker:text-blue-500">
      {children}
    </ul>
  ),

  ol: ({ children }) => (
    <ol className="my-5 list-decimal space-y-3 pl-7 text-[15px] leading-7 text-slate-600 marker:font-bold marker:text-blue-600">
      {children}
    </ol>
  ),

  li: ({ children }) => <li className="pl-1">{children}</li>,

  strong: ({ children }) => (
    <strong className="font-bold text-slate-900">{children}</strong>
  ),

  blockquote: ({ children }) => (
    <blockquote className="my-6 rounded-r-xl border-l-4 border-blue-500 bg-blue-50 px-5 py-4 text-slate-700">
      <div className="mb-2 flex items-center gap-2 text-sm font-bold text-blue-700">
        <Lightbulb size={17} />
        Important note
      </div>
      {children}
    </blockquote>
  ),

 
code: ({ className, children, ...props }) => {
  const isBlock = Boolean(className);

  if (isBlock) {
    return (
      <code
        className={`${className ?? ""} !bg-transparent !text-[#f9fafb] font-mono text-sm`}
        {...props}
      >
        {children}
      </code>
    );
  }

  return (
    <code className="rounded-md bg-blue-100 px-1.5 py-1 font-mono text-[13px] font-bold text-blue-900">
      {children}
    </code>
  );
},

pre: ({ children }) => <CodeCopyBlock>{children}</CodeCopyBlock>,



  hr: () => <hr className="my-8 border-slate-200" />,

  table: ({ children }) => (
    <div className="my-6 overflow-x-auto rounded-xl border border-slate-200">
      <table className="w-full border-collapse text-left text-sm">
        {children}
      </table>
    </div>
  ),

  th: ({ children }) => (
    <th className="bg-slate-100 px-4 py-3 font-bold text-slate-800">
      {children}
    </th>
  ),

  td: ({ children }) => (
    <td className="border-t border-slate-200 px-4 py-3 text-slate-600">
      {children}
    </td>
  ),
};

function LessonPageContent() {
  const params = useParams();

  const skillId = Number(params.skillId);
  const lessonId = Number(params.lessonId);

  const [lesson, setLesson] = useState<Lesson | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    if (
      !Number.isInteger(skillId) ||
      skillId < 1 ||
      !Number.isInteger(lessonId) ||
      lessonId < 1
    ) {
      setError("Invalid lesson address.");
      setLoading(false);
      return;
    }

    async function loadLesson() {
      try {
        setLoading(true);
        setError("");

        const data = await getLesson(lessonId);

        if (data.skill_id !== skillId) {
          throw new Error(
            "This lesson does not belong to this learning area."
          );
        }

        setLesson(data);
      } catch (err) {
        setError(
          err instanceof Error
            ? err.message
            : "Unable to load lesson."
        );
      } finally {
        setLoading(false);
      }
    }

    loadLesson();
  }, [skillId, lessonId]);

  if (loading) {
    return (
      <main className="flex min-h-screen items-center justify-center bg-slate-50">
        <div className="text-center">
          <Loader2 className="mx-auto animate-spin text-blue-600" size={36} />
          <p className="mt-4 text-sm text-slate-500">
            Preparing your lesson...
          </p>
        </div>
      </main>
    );
  }

  if (error || !lesson) {
    return (
      <main className="min-h-screen bg-slate-50 px-6 py-12">
        <div className="mx-auto max-w-3xl rounded-2xl border border-slate-200 bg-white p-8 shadow-sm">
          <AlertCircle className="text-red-500" size={30} />

          <h1 className="mt-4 text-2xl font-bold text-slate-900">
            Unable to open lesson
          </h1>

          <p className="mt-2 text-slate-500">
            {error || "Lesson not found."}
          </p>

          <Link
            href={`/learning/${skillId}`}
            className="mt-6 inline-flex items-center gap-2 font-semibold text-blue-600 hover:underline"
          >
            <ArrowLeft size={17} />
            Back to lessons
          </Link>
        </div>
      </main>
    );
  }

  const readingMinutes = Math.max(
    1,
    Math.ceil(lesson.content.trim().split(/\s+/).length / 200)
  );

  return (
    <main className="min-h-screen bg-slate-50">
      {/* Top navigation */}
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-5 py-4">
          <Link
            href={`/learning/${skillId}`}
            className="inline-flex items-center gap-2 text-sm font-semibold text-slate-600 transition hover:text-blue-600"
          >
            <ArrowLeft size={17} />
            Back to learning area
          </Link>

          <div className="flex items-center gap-2 text-sm font-bold text-blue-700">
            <BookOpen size={19} />
            CodeTutor
          </div>
        </div>
      </header>

      <div className="mx-auto max-w-6xl px-5 py-8 sm:py-12">
        {/* Breadcrumb */}
        <div className="mb-8 flex flex-wrap items-center gap-2 text-xs text-slate-400">
          <Link href="/student" className="hover:text-blue-600">
            Dashboard
          </Link>
          <span>/</span>
          <Link
            href={`/learning/${skillId}`}
            className="hover:text-blue-600"
          >
            Learning area
          </Link>
          <span>/</span>
          <span className="font-semibold text-slate-600">
            {lesson.title}
          </span>
        </div>

        {/* Lesson heading */}
        <section className="overflow-hidden rounded-3xl border border-slate-200 bg-white shadow-sm">
          <div className="bg-gradient-to-r from-blue-700 to-indigo-700 px-7 py-10 text-white sm:px-10">
            <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-white/15">
              <GraduationCap size={27} />
            </div>

            <p className="mt-6 text-xs font-bold uppercase tracking-[0.2em] text-blue-100">
              CodeTutor · Learning material
            </p>

            <h1 className="mt-3 max-w-3xl text-3xl font-bold leading-tight sm:text-4xl">
              {lesson.title}
            </h1>

            <div className="mt-6 flex flex-wrap items-center gap-5 text-sm text-blue-100">
              <span className="flex items-center gap-2">
                <BookOpen size={17} />
                Lesson {lesson.display_order}
              </span>

              <span className="flex items-center gap-2">
                <Clock size={17} />
                {readingMinutes} min read
              </span>
            </div>
          </div>

          {/* Lesson content */}
          <div className="grid gap-10 p-6 sm:p-10 lg:grid-cols-[minmax(0,1fr)_220px]">
            <article className="min-w-0">
              <div className="mb-8 rounded-xl border border-blue-100 bg-blue-50/70 p-5">
                <div className="flex items-center gap-2 font-bold text-blue-800">
                  <BookOpen size={18} />
                  About this lesson
                </div>

                <p className="mt-2 text-sm leading-6 text-blue-900/80">
                  Study the material carefully and explore the examples.
                  Make sure you understand the concepts before continuing
                  to the assessment.
                </p>
              </div>

           
              <div className="lesson-content">
  <ReactMarkdown
    remarkPlugins={[remarkGfm]}
    rehypePlugins={[rehypeHighlight]}
    components={markdownComponents}
  >
    {lesson.content}
  </ReactMarkdown>
</div>
           

              {/* End of lesson */}
              <div className="mt-12 rounded-2xl border border-emerald-100 bg-emerald-50 p-6">
                <div className="flex items-center gap-3">
                  <div className="flex h-10 w-10 items-center justify-center rounded-full bg-white text-emerald-600">
                    <Check size={21} />
                  </div>

                  <div>
                    <h2 className="font-bold text-emerald-900">
                      Finished reading?
                    </h2>
                    <p className="mt-1 text-sm text-emerald-800/80">
                      Make sure you understand the examples before moving on.
                    </p>
                  </div>
                </div>
              </div>

              {/* Navigation */}
              <div className="mt-8 flex flex-col gap-3 border-t border-slate-200 pt-6 sm:flex-row sm:items-center sm:justify-between">
                <Link
                  href={`/learning/${skillId}`}
                  className="inline-flex items-center justify-center gap-2 rounded-xl border border-slate-200 bg-white px-5 py-3 text-sm font-semibold text-slate-700 transition hover:bg-slate-50"
                >
                  <ArrowLeft size={16} />
                  Back to course
                </Link>

                <Link
                  href={`/assessment/${skillId}`}
                  className="inline-flex items-center justify-center gap-2 rounded-xl bg-blue-600 px-6 py-3 text-sm font-semibold text-white shadow-sm transition hover:bg-blue-700"
                >
                  Continue to assessment
                  <ArrowLeft className="rotate-180" size={16} />
                </Link>
              </div>
            </article>

            {/* Right sidebar */}
            <aside className="space-y-5 lg:sticky lg:top-8 lg:self-start">
              <div className="rounded-2xl border border-slate-200 bg-slate-50 p-5">
                <h3 className="font-bold text-slate-900">
                  Learning tips
                </h3>

                <ul className="mt-4 space-y-4 text-sm leading-6 text-slate-600">
                  <li className="flex gap-2">
                    <span className="text-blue-600">•</span>
                    Read each section carefully.
                  </li>

                  <li className="flex gap-2">
                    <span className="text-blue-600">•</span>
                    Study the code examples.
                  </li>

                  <li className="flex gap-2">
                    <span className="text-blue-600">•</span>
                    Try to understand how the code works.
                  </li>

                  <li className="flex gap-2">
                    <span className="text-blue-600">•</span>
                    Test your knowledge in the assessment.
                  </li>
                </ul>
              </div>

              <div className="rounded-2xl border border-blue-100 bg-blue-50 p-5">
                <Lightbulb className="text-blue-600" size={23} />

                <h3 className="mt-3 font-bold text-slate-900">
                  Remember
                </h3>

                <p className="mt-2 text-sm leading-6 text-slate-600">
                  Understanding the concepts is more important than
                  memorizing the code.
                </p>
              </div>
            </aside>
          </div>
        </section>

        <p className="mt-8 text-center text-xs text-slate-400">
          CodeTutor · Learn, practise and improve.
        </p>
      </div>
    </main>
  );
}

export default function LessonPage() {
  return (
    <Suspense
      fallback={
        <main className="flex min-h-screen items-center justify-center bg-slate-50">
          <Loader2 className="animate-spin text-blue-600" size={32} />
        </main>
      }
    >
      <LessonPageContent />
    </Suspense>
  );
}
