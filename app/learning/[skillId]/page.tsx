
"use client";

import { useEffect, useState , Suspense} from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import {
  ArrowLeft,
  BookOpen,
  Loader2,
  AlertCircle,
  Code2,
} from "lucide-react";

import {
  getSkill,
  getSkillLessons,
  Skill,
  Lesson,
} from "@/lib/api";
import {  useRouter } from "next/navigation";


 function SkillDetailPageContent() {
  const params = useParams();
  const router = useRouter();
  const skillId = Number(params.skillId);

  const [skill, setSkill] = useState<Skill | null>(null);
  const [lessons, setLessons] = useState<Lesson[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!Number.isInteger(skillId) || skillId < 1) {
      setError("Invalid learning area.");
      setLoading(false);
      return;
    }

    async function loadSkill() {
      try {
        const [skillData, lessonData] = await Promise.all([
          getSkill(skillId),
          getSkillLessons(skillId),
        ]);

        setSkill(skillData);
        setLessons(lessonData);
      } catch (err) {
        setError(
          err instanceof Error
            ? err.message
            : "Unable to load this learning area."
        );
      } finally {
        setLoading(false);
      }
    }

    loadSkill();
  }, [skillId]);

  if (loading) {
    return (
      <main className="flex min-h-screen items-center justify-center">
        <Loader2 className="animate-spin text-blue-600" size={32} />
      </main>
    );
  }

  if (error || !skill) {
    return (
      <main className="min-h-screen bg-slate-50 p-8">
        <div className="mx-auto max-w-4xl rounded-2xl bg-white p-8">
          <AlertCircle className="text-red-500" size={28} />
          <h1 className="mt-4 text-xl font-bold">
            Unable to load learning area
          </h1>
          <p className="mt-2 text-slate-500">
            {error || "Learning area not found."}
          </p>
          <Link
            href="/learning"
            className="mt-6 inline-block font-semibold text-blue-600"
          >
            Back to learning areas
          </Link>
        </div>
      </main>
    );
  }

  return (
    <main className="min-h-screen bg-slate-50 px-6 py-10">
      <div className="mx-auto max-w-5xl">

        <Link
          href="/learning"
          className="inline-flex items-center gap-2 text-sm font-medium text-blue-600 hover:underline"
        >
          <ArrowLeft size={17} />
          All learning areas
        </Link>

        <div className="mt-8 rounded-3xl bg-white p-8 shadow-sm border border-slate-200">
          <div className="flex h-14 w-14 items-center justify-center rounded-2xl bg-blue-50 text-blue-600">
            <Code2 size={30} />
          </div>

          <span className="mt-5 inline-block rounded-full bg-blue-50 px-3 py-1 text-xs font-semibold text-blue-700">
            {skill.category}
          </span>

          <h1 className="mt-4 text-3xl font-bold text-slate-900">
            {skill.title}
          </h1>

          <p className="mt-3 text-slate-500">
            {skill.description}
          </p>

          <div className="mt-6 flex items-center gap-2 text-sm text-slate-500">
            <BookOpen size={18} />
            {lessons.length} lessons available
          </div>
          <Link
                 
                    href={`/assessment/${skillId}`}
                    className="mt-4 inline-block rounded-lg bg-blue-600 px-4 py-2 text-sm font-semibold text-white hover:bg-blue-700"
                  >
                    Start assessment
                  </Link>
        </div>

        <div className="mt-10">
          <h2 className="text-2xl font-bold text-slate-900">
            Course lessons
          </h2>

          <p className="mt-2 text-slate-500">
            Work through these lessons to build your understanding.
          </p>
        </div>

        <div className="mt-6 space-y-4">
          {lessons.map((lesson, index) => (
            <article
              key={lesson.id}
              className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm"
            >
              <div className="flex items-start gap-4">
                <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-blue-50 font-bold text-blue-600">
                  {index + 1}
                </div>

                <div className="flex-1">
                  <h3 className="text-lg font-bold text-slate-900">
                    {lesson.title}
                  </h3>

                  <p className="mt-2 text-sm text-slate-500">
                    Lesson {index + 1} · {skill.category}
                  </p>

                  <Link
                    href={`/learning/${skillId}/lessons/${lesson.id}`}
                    className="mt-4 inline-block rounded-lg bg-blue-600 px-4 py-2 text-sm font-semibold text-white hover:bg-blue-700"
                  >
                    Start lesson
                  </Link>

                </div>
              </div>
            </article>
          ))}

          {lessons.length === 0 && (
            <p className="rounded-xl bg-white p-6 text-slate-500">
              No lessons are available yet.
            </p>
          )}
        </div>

      </div>
    </main>
  );
}
export default function SkillDetailPage() {
  return (
    <Suspense
      fallback={
        <main className="flex min-h-screen items-center justify-center">
          <p className="text-slate-500">Loading learning area...</p>
        </main>
      }
    >
      <SkillDetailPageContent />
    </Suspense>
  );
}