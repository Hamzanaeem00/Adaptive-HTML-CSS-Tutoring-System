
"use client";

import { useEffect, useMemo, useState } from "react";
import { useRouter } from "next/navigation";
import {
  Code2,
  BookOpen,
  LayoutDashboard,
  LogOut,
  UserRound,
  ArrowRight,
  Brain,
  TrendingUp,
  Target,
  Lightbulb,
  CircleCheck,
  RefreshCw,
  Lock,
  Unlock,
  ShieldCheck,
} from "lucide-react";
import Link from "next/link";

import {
  getCurrentStudent,
  logoutStudent,
  getSkills,
  getMyRecommendations,
  Student,
  Skill,
  LearningRecommendation,
} from "@/lib/api";

function getActionLabel(action: LearningRecommendation["action"]) {
  const labels = {
    revise_lessons: "Revise lessons",
    practise_more: "Practise more",
    start_learning: "Start learning",
    continue_practising: "Keep practising",
    move_forward: "Explore next",
  };

  return labels[action];
}

function getActionStyle(action: LearningRecommendation["action"]) {
  if (action === "revise_lessons") return "bg-rose-50 text-rose-700";
  if (action === "practise_more") return "bg-amber-50 text-amber-700";
  if (action === "move_forward") return "bg-emerald-50 text-emerald-700";
  return "bg-blue-50 text-blue-700";
}

function getMasteryColor(score: number | null) {
  if (score === null) return "bg-slate-300";
  if (score < 50) return "bg-rose-500";
  if (score < 70) return "bg-amber-500";
  if (score < 85) return "bg-blue-600";
  return "bg-emerald-500";
}

export default function StudentDashboard() {
  const router = useRouter();

  const [student, setStudent] = useState<Student | null>(null);
  const [skills, setSkills] = useState<Skill[]>([]);
  const [recommendations, setRecommendations] =
    useState<LearningRecommendation[]>([]);

  const [loading, setLoading] = useState(true);
  const [dataError, setDataError] = useState("");

  useEffect(() => {
    let active = true;

    async function loadDashboard() {
      try {
        const profile = await getCurrentStudent();

        if (profile.role !== "student") {
          router.replace("/");
          return;
        }

        if (active) setStudent(profile);

        const [skillsResponse, recommendationsResponse] =
          await Promise.all([
            getSkills(),
            getMyRecommendations(),
          ]);

        if (active) {
          setSkills(skillsResponse);
          setRecommendations(
            recommendationsResponse.recommendations
          );
        }
      } catch (err) {
        if (active) {
          const message =
            err instanceof Error
              ? err.message
              : "Could not load dashboard.";

          if (
            message.toLowerCase().includes("unauthorized") ||
            message.toLowerCase().includes("not authenticated")
          ) {
            router.replace("/login");
          } else {
            setDataError(message);
          }
        }
      } finally {
        if (active) setLoading(false);
      }
    }

    loadDashboard();

    return () => {
      active = false;
    };
  }, [router]);

  async function handleLogout() {
    try {
      await logoutStudent();
    } finally {
      router.replace("/login");
      router.refresh();
    }
  }

  const assessed = recommendations.filter(
    (item) => item.mastery_score !== null
  );

  const overallMastery = useMemo(() => {
    if (assessed.length === 0) return null;

    const total = assessed.reduce(
      (sum, item) => sum + (item.mastery_score ?? 0),
      0
    );

    return Math.round(total / assessed.length);
  }, [recommendations]);

  const totalRecentQuestions = recommendations.reduce(
    (sum, item) =>
      sum + (item.recent_performance?.recent_questions ?? 0),
    0
  );

  const recentItems = recommendations.filter(
    (item) => item.recent_performance !== null
  );

  const averageAccuracy = recentItems.length
    ? Math.round(
        recentItems.reduce(
          (sum, item) =>
            sum + (item.recent_performance?.recent_accuracy ?? 0),
          0
        ) / recentItems.length
      )
    : null;

  const topRecommendation = recommendations[0] ?? null;

  const unlockedCount = skills.filter(
    (skill) => skill.is_unlocked
  ).length;

  const completedCount = skills.filter(
    (skill) => skill.is_completed
  ).length;

  const progressionPercentage = skills.length
    ? Math.round((unlockedCount / skills.length) * 100)
    : 0;

  if (loading) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-slate-50 text-slate-500">
        Loading your dashboard...
      </div>
    );
  }

  if (!student) return null;

  return (
    <main className="min-h-screen bg-[#F8FAFC]">

      {/* SIDEBAR */}
      <aside className="fixed hidden h-screen w-64 border-r border-slate-200 bg-white p-6 lg:block">

        <div className="flex items-center gap-2 text-xl font-extrabold">
          <div className="rounded-xl bg-blue-600 p-2 text-white">
            <Code2 size={22} />
          </div>

          <span className="text-gray-300">
            Code<span className="text-blue-600">Tutor</span>
          </span>
        </div>

        <p className="mb-4 mt-12 text-xs font-bold uppercase tracking-wider text-slate-400">
          Workspace
        </p>

        <div className="flex items-center gap-3 rounded-xl bg-blue-50 px-4 py-3 font-semibold text-blue-700">
          <LayoutDashboard size={19} />
          Dashboard
        </div>

        <Link
          href="/learning"
          className="mt-2 flex items-center gap-3 rounded-xl px-4 py-3 text-slate-600 transition hover:bg-blue-50 hover:text-blue-600"
        >
          <BookOpen size={20} />
          Learning
        </Link>

        {/* <div className="mt-3 flex items-center gap-3 rounded-xl px-4 py-3 text-sm text-slate-500">
          <UserRound size={19} />
          My profile
        </div> */}

        <button
          onClick={handleLogout}
          className="absolute bottom-8 left-6 flex items-center gap-3 text-sm font-semibold text-slate-500 hover:text-red-600"
        >
          <LogOut size={19} />
          Log out
        </button>
      </aside>

      {/* MAIN CONTENT */}
      <section className="px-6 py-8 lg:ml-64 lg:px-10">

        {/* HEADER */}
        <div className="flex flex-col justify-between gap-5 md:flex-row md:items-center">
          <div>
            <p className="text-sm text-slate-500">Student workspace</p>

            <h1 className="mt-1  text-3xl font-extrabold text-slate-900">
              Welcome, {student.name.split(" ")[0]}!
            </h1>

            <p className="mt-2 text-sm text-slate-500">
              Here is your learning progress and recommended next step.
            </p>
          </div>

          <div className="flex items-center gap-3 rounded-xl border border-slate-200 bg-white p-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-full bg-blue-100 font-bold text-blue-700">
              {student.name.charAt(0).toUpperCase()}
            </div>

            <div>
              <p className="text-sm font-bold text-gray-600 ">{student.name}</p>
              <p className="text-xs text-slate-500">
                {student.student_id || "Student"}
              </p>
            </div>
          </div>
        </div>

        {/* ERROR */}
        {dataError && (
          <div className="mt-6 rounded-xl border border-amber-200 bg-amber-50 p-4 text-sm text-amber-800">
            Could not load dashboard statistics: {dataError}

            <button
              onClick={() => window.location.reload()}
              className="ml-2 inline-flex items-center gap-1 font-semibold underline"
            >
              <RefreshCw size={13} /> Try again
            </button>
          </div>
        )}

        {/* WELCOME CARD */}
        <div className="mt-9 rounded-3xl bg-gradient-to-r from-blue-950 to-blue-700 p-8 text-white md:p-10">
          <div className="max-w-2xl">
            <div className="flex items-center gap-2 text-sm font-semibold text-blue-200">
              <Brain size={18} />
              YOUR PERSONAL LEARNING SPACE
            </div>

            <h2 className="mt-5 text-3xl font-extrabold">
              Learn something new today.
            </h2>

            <p className="mt-4 leading-7 text-blue-100">
              Build your HTML and CSS knowledge through interactive questions,
              personalised feedback and adaptive practice.
            </p>

            <Link
              href="/learning"
              className="mt-6 inline-flex items-center gap-2 rounded-xl bg-white px-5 py-3 text-sm font-bold text-blue-900 hover:bg-blue-50"
            >
              Continue learning <ArrowRight size={17} />
            </Link>
          </div>
        </div>

        {/* LEARNING PROGRESSION */}
        <div className="mt-9 rounded-3xl border border-slate-200 bg-white p-6 md:p-8">

          <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-start">
            <div>
              <div className="flex items-center gap-2 text-blue-600">
                <ShieldCheck size={21} />
                <span className="text-xs font-bold uppercase tracking-wider">
                  Progressive learning
                </span>
              </div>

              <h2 className="mt-3 text-2xl font-extrabold text-slate-900">
                Your learning journey
              </h2>

              <p className="mt-2 max-w-xl text-sm leading-6 text-slate-500">
                Complete each learning area to unlock the next level.
                Demonstrate your understanding before moving forward.
              </p>
            </div>

            <div className="rounded-xl bg-blue-50 px-4 py-3">
              <p className="text-xs font-semibold text-blue-600">
                LEVELS UNLOCKED
              </p>
              <p className="mt-1 text-2xl font-extrabold text-blue-900">
                {unlockedCount} / {skills.length}
              </p>
            </div>
          </div>

          {/* PROGRESSION BAR */}
          <div className="mt-7">
            <div className="mb-2 flex justify-between text-xs font-semibold">
              <span className="text-slate-600">Learning progression</span>
              <span className="text-blue-600">
                {progressionPercentage}%
              </span>
            </div>

            <div className="h-3 overflow-hidden rounded-full bg-slate-100">
              <div
                className="h-full rounded-full bg-blue-600 transition-all duration-500"
                style={{ width: `${progressionPercentage}%` }}
              />
            </div>

            <p className="mt-2 text-xs text-slate-500">
              {completedCount} of {skills.length} learning areas passed.
            </p>
          </div>

          {/* UNLOCKING REQUIREMENTS */}
          <div className="mt-7 rounded-2xl bg-slate-50 p-5">
            <h3 className="font-bold text-slate-900">
              How to unlock your next level
            </h3>

            <p className="mt-1 text-sm text-slate-500">
              Meet all three requirements in the mastery assessment.
            </p>

            <div className="mt-5 grid gap-4 md:grid-cols-3">

              <div className="flex items-start gap-3">
                <div className="rounded-lg bg-emerald-100 p-2 text-emerald-700">
                  <Target size={19} />
                </div>

                <div>
                  <p className="text-sm font-bold text-slate-800">
                    At least 75%
                  </p>
                  <p className="mt-1 text-xs leading-5 text-slate-500">
                    Achieve a quiz score of 75% or higher.
                  </p>
                </div>
              </div>

              <div className="flex items-start gap-3">
                <div className="rounded-lg bg-emerald-100 p-2 text-emerald-700">
                  <Lightbulb size={19} />
                </div>

                <div>
                  <p className="text-sm font-bold text-slate-800">
                    Zero hints
                  </p>
                  <p className="mt-1 text-xs leading-5 text-slate-500">
                    Complete the assessment without using hints.
                  </p>
                </div>
              </div>

              <div className="flex items-start gap-3">
                <div className="rounded-lg bg-emerald-100 p-2 text-emerald-700">
                  <CircleCheck size={19} />
                </div>

                <div>
                  <p className="text-sm font-bold text-slate-800">
                    Verify understanding
                  </p>
                  <p className="mt-1 text-xs leading-5 text-slate-500">
                    Complete all required follow-up questions.
                  </p>
                </div>
              </div>

            </div>
          </div>

          {/* LEVEL LIST */}
          <div className="mt-7 space-y-3">
            {skills.map((skill, index) => (
              <div
                key={skill.id}
                className={`flex flex-col gap-3 rounded-2xl border p-4 sm:flex-row sm:items-center sm:justify-between ${
                  skill.is_unlocked
                    ? "border-blue-100 bg-white"
                    : "border-slate-200 bg-slate-50"
                }`}
              >
                <div className="flex items-center gap-4">

                  <div
                    className={`flex h-11 w-11 shrink-0 items-center justify-center rounded-xl ${
                      skill.is_completed
                        ? "bg-emerald-100 text-emerald-700"
                        : skill.is_unlocked
                        ? "bg-blue-100 text-blue-700"
                        : "bg-slate-200 text-slate-500"
                    }`}
                  >
                    {skill.is_completed ? (
                      <CircleCheck size={22} />
                    ) : skill.is_unlocked ? (
                      <Unlock size={21} />
                    ) : (
                      <Lock size={21} />
                    )}
                  </div>

                  <div>
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="text-xs font-bold text-slate-400">
                        LEVEL {String(index + 1).padStart(2, "0")}
                      </span>

                      {skill.is_completed && (
                        <span className="rounded-full bg-emerald-100 px-2 py-1 text-[10px] font-bold text-emerald-700">
                          COMPLETED
                        </span>
                      )}

                      {skill.is_unlocked && !skill.is_completed && (
                        <span className="rounded-full bg-blue-100 px-2 py-1 text-[10px] font-bold text-blue-700">
                          UNLOCKED
                        </span>
                      )}

                      {!skill.is_unlocked && (
                        <span className="rounded-full bg-slate-200 px-2 py-1 text-[10px] font-bold text-slate-600">
                          LOCKED
                        </span>
                      )}
                    </div>

                    <h3 className="mt-1 font-bold text-slate-900">
                      {skill.title}
                    </h3>

                    <p className="mt-1 text-xs text-slate-500">
                      {skill.is_completed
                        ? "You have passed this learning area."
                        : skill.is_unlocked
                        ? "You can access this learning area."
                        : skill.unlock_requirement ||
                          "Complete the previous level to unlock."}
                    </p>
                  </div>
                </div>

                {skill.is_unlocked ? (
                  <Link
                    href={`/learning/${skill.id}`}
                    className="inline-flex items-center justify-center gap-2 rounded-xl bg-blue-600 px-4 py-2.5 text-sm font-semibold text-white transition hover:bg-blue-700"
                  >
                    {skill.is_completed ? "Review lessons" : "Start learning"}
                    <ArrowRight size={15} />
                  </Link>
                ) : (
                  <div className="flex items-center gap-2 text-sm font-medium text-slate-400">
                    <Lock size={15} />
                    Complete previous level
                  </div>
                )}
              </div>
            ))}

            {skills.length === 0 && (
              <p className="rounded-xl bg-slate-50 p-5 text-sm text-slate-500">
                No learning areas are available yet.
              </p>
            )}
          </div>
        </div>

        {/* STATISTICS */}
        <div className="mt-8 grid gap-5 sm:grid-cols-2 xl:grid-cols-4">

          <div className="rounded-2xl border border-slate-200 bg-white p-6">
            <div className="flex items-center justify-between">
              <p className="text-sm text-slate-500">Overall mastery</p>
              <TrendingUp className="text-blue-600" size={20} />
            </div>

            <h3 className="mt-3 text-3xl font-extrabold text-slate-900">
              {overallMastery === null ? "—" : `${overallMastery}%`}
            </h3>

            <p className="mt-1 text-xs text-slate-500">
              {assessed.length} of {skills.length} skills assessed
            </p>
          </div>

          <div className="rounded-2xl border border-slate-200 bg-white p-6">
            <div className="flex items-center justify-between">
              <p className="text-sm text-slate-500">Learning areas</p>
              <BookOpen className="text-blue-600" size={20} />
            </div>

            <h3 className="mt-3 text-3xl font-extrabold text-slate-900">
              {skills.length}
            </h3>

            <p className="mt-1 text-xs text-slate-500">
              HTML and CSS learning areas
            </p>
          </div>

          <div className="rounded-2xl border border-slate-200 bg-white p-6">
            <div className="flex items-center justify-between">
              <p className="text-sm text-slate-500">Recent questions</p>
              <Target className="text-blue-600" size={20} />
            </div>

            <h3 className="mt-3 text-3xl font-extrabold text-slate-900">
              {totalRecentQuestions}
            </h3>

            <p className="mt-1 text-xs text-slate-500">
              From recent completed assessments
            </p>
          </div>

          <div className="rounded-2xl border border-slate-200 bg-white p-6">
            <div className="flex items-center justify-between">
              <p className="text-sm text-slate-500">Recent accuracy</p>
              <CircleCheck className="text-emerald-600" size={20} />
            </div>

            <h3 className="mt-3 text-3xl font-extrabold text-slate-900">
              {averageAccuracy === null ? "—" : `${averageAccuracy}%`}
            </h3>

            <p className="mt-1 text-xs text-slate-500">
              Average across skills with recent attempts
            </p>
          </div>
        </div>

        {/* RECOMMENDATION */}
        <div className="mt-10">
          <div className="mb-5">
            <h2 className="text-2xl font-bold text-slate-900">
              Your next learning step
            </h2>

            <p className="mt-2 text-sm text-slate-500">
              Recommendations based on your mastery and recent answers.
            </p>
          </div>

          {topRecommendation ? (
            <div className="rounded-2xl border border-blue-100 bg-white p-6 shadow-sm">
              <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-start">

                <div className="flex gap-4">
                  <div className="rounded-xl bg-blue-50 p-3 text-blue-700">
                    <Lightbulb size={23} />
                  </div>

                  <div>
                    <span
                      className={`inline-flex rounded-full px-3 py-1 text-xs font-bold ${getActionStyle(
                        topRecommendation.action
                      )}`}
                    >
                      {getActionLabel(topRecommendation.action)}
                    </span>

                    <h3 className="mt-3 text-lg font-bold text-slate-900">
                      {topRecommendation.skill_title}
                    </h3>

                    <p className="mt-2 max-w-2xl text-sm leading-6 text-slate-600">
                      {topRecommendation.message}
                    </p>
                  </div>
                </div>

                <Link
                  href="/learning"
                  className="inline-flex shrink-0 items-center justify-center gap-2 rounded-xl bg-blue-600 px-5 py-3 text-sm font-semibold text-white hover:bg-blue-700"
                >
                  Go to learning <ArrowRight size={16} />
                </Link>
              </div>
            </div>
          ) : (
            <div className="rounded-2xl border border-slate-200 bg-white p-6 text-sm text-slate-600">
              Complete an assessment to receive a personalized recommendation.
            </div>
          )}
        </div>


  
        {/* PROFILE */}
        <div className="mt-10 rounded-2xl border border-slate-200 bg-white p-6">
          <div className="flex items-center gap-3">
            <div className="rounded-xl bg-slate-100 p-3 text-slate-600">
              <UserRound size={21} />
            </div>

            <div>
              <h2 className="font-bold text-slate-900">Student profile</h2>
              <p className="text-sm text-slate-500">
                Your account and learning information
              </p>
            </div>
          </div>

          <div className="mt-5 grid gap-4 sm:grid-cols-3">
            <div>
              <p className="text-xs text-slate-400">Full name</p>
              <p className="mt-1 text-sm font-semibold text-slate-800">
                {student.name}
              </p>
            </div>

            <div>
              <p className="text-xs text-slate-400">Student ID</p>
              <p className="mt-1 text-sm font-semibold text-slate-800">
                {student.student_id || "Not assigned"}
              </p>
            </div>

            <div>
              <p className="text-xs text-slate-400">Learning level</p>
              <p className="mt-1 text-sm font-semibold text-slate-800">
                {student.learning_status || "Beginner"}
              </p>
            </div>
          </div>
        </div>

      </section>
    </main>
  );
}
