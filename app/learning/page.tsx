
"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import {
  BookOpen,
  Lock,
  ArrowRight,
  Loader2,
  AlertCircle,
} from "lucide-react";

import {
  getSkills,
  getMyRecommendations,
  Skill,
  LearningRecommendation,
} from "@/lib/api";

function getMasteryColor(score: number | null) {
  if (score === null) return "bg-slate-300";
  if (score >= 75) return "bg-emerald-500";
  if (score >= 50) return "bg-blue-500";
  if (score >= 30) return "bg-amber-500";
  return "bg-red-400";
}

function getActionStyle(action: string) {
  switch (action?.toLowerCase()) {
    case "revise":
    case "revision":
      return "bg-red-100 text-red-700";
    case "practice":
      return "bg-amber-100 text-amber-700";
    case "continue":
      return "bg-blue-100 text-blue-700";
    case "completed":
      return "bg-emerald-100 text-emerald-700";
    default:
      return "bg-slate-100 text-slate-600";
  }
}

function getActionLabel(action: string) {
  switch (action?.toLowerCase()) {
    case "revise":
    case "revision":
      return "Needs revision";
    case "practice":
      return "More practice";
    case "continue":
      return "Continue learning";
    case "completed":
      return "Completed";
    default:
      return action || "Continue learning";
  }
}

export default function LearningPage() {
  const [skills, setSkills] = useState<Skill[]>([]);
  const [recommendations, setRecommendations] = useState<
    LearningRecommendation[]
  >([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadLearningData() {
      try {
        const [skillsData, recommendationsData] = await Promise.all([
          getSkills(),
          getMyRecommendations(),
        ]);

        setSkills(skillsData);
        setRecommendations(recommendationsData.recommendations);
      } catch (err) {
        setError(
          err instanceof Error
            ? err.message
            : "Unable to load learning areas."
        );
      } finally {
        setLoading(false);
      }
    }

    loadLearningData();
  }, []);

  if (loading) {
    return (
      <main className="flex min-h-screen items-center justify-center bg-slate-50">
        <Loader2 className="animate-spin text-blue-600" size={32} />
      </main>
    );
  }

  return (
    <main className="min-h-screen bg-slate-50 px-6 py-10">
      <div className="mx-auto max-w-6xl">

        <Link
          href="/student"
          className="text-sm font-medium text-blue-600 hover:underline"
        >
          ← Back to dashboard
        </Link>

        {/* Page heading */}
        <div className="mt-8">
          <h1 className="text-3xl font-bold text-slate-900">
            Your Learning Areas
          </h1>

          <p className="mt-2 text-sm text-slate-500">
            Track your mastery, follow recommendations, and unlock new
            learning areas as you progress.
          </p>
        </div>

        {/* Error */}
        {error && (
          <div className="mt-6 flex items-center gap-2 rounded-xl bg-red-50 p-4 text-red-600">
            <AlertCircle size={20} />
            {error}
          </div>
        )}

        {/* Skills */}
        {!error && (
          <>
            <div className="mt-8 flex flex-wrap gap-3">
              <span className="rounded-full bg-blue-50 px-4 py-2 text-sm font-semibold text-blue-700">
                {skills.filter((skill) => skill.is_unlocked).length} Unlocked
              </span>

              <span className="rounded-full bg-emerald-50 px-4 py-2 text-sm font-semibold text-emerald-700">
                {skills.filter((skill) => skill.is_completed).length} Completed
              </span>

              <span className="rounded-full bg-slate-200 px-4 py-2 text-sm font-semibold text-slate-600">
                {skills.filter((skill) => !skill.is_unlocked).length} Locked
              </span>
            </div>

            {skills.length === 0 ? (
              <p className="mt-8 text-slate-500">
                No learning areas are available yet.
              </p>
            ) : (
              <div className="mt-6 grid gap-5 md:grid-cols-2 xl:grid-cols-3">
                {skills.map((skill, index) => {
                  const recommendation = recommendations.find(
                    (item) => item.skill_id === skill.id
                  );

                  const score = recommendation?.mastery_score ?? null;
                  const recent = recommendation?.recent_performance ?? null;

                  return (
                    <div
                      key={skill.id}
                      className={`rounded-2xl border p-6 transition ${
                        skill.is_unlocked
                          ? "border-slate-200 bg-white hover:-translate-y-1 hover:border-blue-300 hover:shadow-lg"
                          : "border-slate-200 bg-slate-100"
                      }`}
                    >
                      {/* Icon and number */}
                      <div className="flex items-center justify-between">
                        <div
                          className={`rounded-xl p-3 ${
                            skill.is_unlocked
                              ? "bg-blue-50 text-blue-600"
                              : "bg-slate-200 text-slate-500"
                          }`}
                        >
                          {skill.is_unlocked ? (
                            <BookOpen size={21} />
                          ) : (
                            <Lock size={21} />
                          )}
                        </div>

                        <span className="text-xs font-bold text-slate-400">
                          {String(index + 1).padStart(2, "0")}
                        </span>
                      </div>

                      {/* Skill details */}
                      <h3 className="mt-5 font-bold text-slate-900">
                        {skill.title}
                      </h3>

                      <p className="mt-1 text-xs text-slate-500">
                        {skill.category}
                      </p>

                      <p className="mt-2 min-h-10 text-sm leading-5 text-slate-500">
                        {skill.description}
                      </p>

                      <div className="mt-5 flex items-center justify-between">
                        <span className="text-sm text-slate-500">
                          Mastery
                        </span>

                        <span className="text-sm font-bold text-slate-900">
                          {score === null
                            ? "Not assessed"
                            : `${Math.round(score)}%`}
                        </span>
                      </div>

                      {/* Mastery progress bar */}
                      <div className="mt-2 h-2 overflow-hidden rounded-full bg-slate-100">
                        <div
                          className={`h-full rounded-full transition-all ${getMasteryColor(
                            score
                          )}`}
                          style={{
                            width: `${Math.min(score ?? 0, 100)}%`,
                          }}
                        />
                      </div>

                      {/* Mastery level and status */}
                      <div className="mt-3 flex items-center justify-between gap-2">
                        <span className="text-xs text-slate-500">
                          {recommendation?.mastery_level ?? "Not assessed"}
                        </span>

                        {skill.is_completed ? (
                          <span className="rounded-full bg-emerald-100 px-2 py-1 text-[11px] font-semibold text-emerald-700">
                            Completed
                          </span>
                        ) : !skill.is_unlocked ? (
                          <span className="rounded-full bg-slate-200 px-2 py-1 text-[11px] font-semibold text-slate-600">
                            Locked
                          </span>
                        ) : recommendation ? (
                          <span
                            className={`rounded-full px-2 py-1 text-[11px] font-semibold ${getActionStyle(
                              recommendation.action
                            )}`}
                          >
                            {getActionLabel(recommendation.action)}
                          </span>
                        ) : null}
                      </div>

                      {/* Recent performance */}
                      {recent && (
                        <div className="mt-4 grid grid-cols-2 gap-2 border-t border-slate-100 pt-4">
                          <div>
                            <p className="text-[11px] text-slate-400">
                              Recent accuracy
                            </p>

                            <p className="mt-1 text-sm font-bold text-slate-800">
                              {recent.recent_accuracy}%
                            </p>
                          </div>

                          <div>
                            <p className="text-[11px] text-slate-400">
                              Hint usage
                            </p>

                            <p className="mt-1 text-sm font-bold text-slate-800">
                              {recent.hint_usage_rate}%
                            </p>
                          </div>
                        </div>
                      )}

                      {/* Navigation */}
                      {skill.is_unlocked ? (
                        <Link
                          href={`/learning/${skill.id}`}
                          className="mt-5 inline-flex items-center gap-2 text-sm font-semibold text-blue-600 hover:text-blue-700"
                        >
                          Open learning area
                          <ArrowRight size={15} />
                        </Link>
                      ) : (
                        <p className="mt-5 flex items-center gap-2 text-xs font-medium text-slate-400">
                          <Lock size={13} />
                          Complete the previous level first
                        </p>
                      )}
                    </div>
                  );
                })}
              </div>
            )}
          </>
        )}
      </div>
    </main>
  );
}
