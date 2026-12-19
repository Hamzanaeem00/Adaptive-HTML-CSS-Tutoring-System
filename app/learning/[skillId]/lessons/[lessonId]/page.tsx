
"use client";

import { Suspense, useEffect, useState } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import {
  ArrowLeft,
  BookOpen,
  Loader2,
  AlertCircle,
} from "lucide-react";

import { getLesson, Lesson } from "@/lib/api";

function LessonPageContent()  {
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
        const data = await getLesson(lessonId);

        if (data.skill_id !== skillId) {
          throw new Error("This lesson does not belong to this learning area.");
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
      <main className="flex min-h-screen items-center justify-center">
        <Loader2 className="animate-spin text-blue-600" size={32} />
      </main>
    );
  }

  if (error || !lesson) {
    return (
      <main className="min-h-screen bg-slate-50 p-8">
        <div className="mx-auto max-w-3xl rounded-2xl bg-white p-8">
          <AlertCircle className="text-red-500" size={28} />
          <h1 className="mt-4 text-xl font-bold">
            Unable to open lesson
          </h1>
          <p className="mt-2 text-slate-500">{error}</p>
          <Link
            href={`/learning/${skillId}`}
            className="mt-6 inline-block text-blue-600 hover:underline"
          >
            Back to lessons
          </Link>
        </div>
      </main>
    );
  }

  return (
    <main className="min-h-screen bg-slate-50 px-5 py-10">
      <div className="mx-auto max-w-4xl">

        <Link
          href={`/learning/${skillId}`}
          className="inline-flex items-center gap-2 text-sm font-medium text-blue-600 hover:underline"
        >
          <ArrowLeft size={17} />
          Back to lessons
        </Link>

        <article className="mt-8 overflow-hidden rounded-3xl border border-slate-200 bg-white shadow-sm">

          <div className="border-b border-slate-100 bg-blue-50/60 p-8">
            <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-white text-blue-600 shadow-sm">
              <BookOpen size={25} />
            </div>

            <p className="mt-5 text-sm font-semibold text-blue-600">
              CODETUTOR LESSON
            </p>

            <h1 className="mt-2 text-3xl font-bold text-slate-900">
              {lesson.title}
            </h1>

            <p className="mt-3 text-sm text-slate-500">
              Lesson {lesson.display_order}
            </p>
          </div>

          <div className="p-8">
            <div className="whitespace-pre-wrap break-words font-sans text-sm leading-7 text-slate-700">
              {lesson.content}
            </div>
          </div>

          <div className="border-t border-slate-100 p-6">
            <Link
              href={`/learning/${skillId}`}
              className="inline-flex items-center gap-2 rounded-xl bg-blue-600 px-5 py-3 text-sm font-semibold text-white transition hover:bg-blue-700"
            >
              <ArrowLeft size={16} />
              Back to course
            </Link>
          </div>

        </article>
      </div>
    </main>
  );
}
export default function LessonPage() {
  return (
    <Suspense
      fallback={
        <main className="flex min-h-screen items-center justify-center">
          <p className="text-slate-500">Loading lesson...</p>
        </main>
      }
    >
      <LessonPageContent />
    </Suspense>
  );
}