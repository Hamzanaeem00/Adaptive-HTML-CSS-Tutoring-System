 "use client";

import { Suspense, useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import {
  startAssessment,
  submitAssessmentAnswer,
  submitFollowUp,
  completeAssessment,
  getQuestionHint,
  AssessmentQuestion,
  AssessmentResult,
  AnswerResponse,
  FollowUpResponse,
} from "@/lib/api";

function QuizContent() {
  const params = useParams<{ skillId: string }>();
  const router = useRouter();
  const skillId = Number(params.skillId);

  const [attemptId, setAttemptId] = useState<number | null>(null);
  const [questions, setQuestions] = useState<AssessmentQuestion[]>([]);
  const [currentIndex, setCurrentIndex] = useState(0);
  const [selectedAnswer, setSelectedAnswer] = useState("");
  const [answerResult, setAnswerResult] = useState<AnswerResponse | null>(null);

  const [followUpSelected, setFollowUpSelected] = useState("");
  const [followUpResult, setFollowUpResult] =
    useState<FollowUpResponse | null>(null);

  const [hint, setHint] = useState("");
  const [hintUsed, setHintUsed] = useState(false);
  const [hintLoading, setHintLoading] = useState(false);

  const [result, setResult] = useState<AssessmentResult | null>(null);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadAssessment() {
      try {
        const data = await startAssessment(skillId);
        setAttemptId(data.attempt_id);
        setQuestions(data.questions);
      } catch (err) {
        setError(
          err instanceof Error ? err.message : "Could not start assessment."
        );
      } finally {
        setLoading(false);
      }
    }

    if (Number.isInteger(skillId) && skillId > 0) {
      loadAssessment();
    } else {
      setError("Invalid learning area.");
      setLoading(false);
    }
  }, [skillId]);

  const currentQuestion = questions[currentIndex];

  async function handleShowHint() {
    if (!attemptId || !currentQuestion || hintLoading || hint) return;

    setHintLoading(true);
    setError("");

    try {
      const response = await getQuestionHint(attemptId, currentQuestion.id);
      setHint(response.hint);
      setHintUsed(true);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not load hint.");
    } finally {
      setHintLoading(false);
    }
  }

  async function handleAnswerSubmit() {
    if (!attemptId || !currentQuestion || !selectedAnswer) return;

    setSubmitting(true);
    setError("");

    try {
      const response = await submitAssessmentAnswer(
        attemptId,
        currentQuestion.id,
        selectedAnswer,
        hintUsed
      );
      setAnswerResult(response);
    } catch (err) {
      setError(
        err instanceof Error ? err.message : "Could not submit answer."
      );
    } finally {
      setSubmitting(false);
    }
  }

  async function handleFollowUpSubmit() {
    if (!attemptId || !currentQuestion || !followUpSelected) return;

    setSubmitting(true);
    setError("");

    try {
      const response = await submitFollowUp(
        attemptId,
        currentQuestion.id,
        followUpSelected
      );
      setFollowUpResult(response);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Could not submit understanding check."
      );
    } finally {
      setSubmitting(false);
    }
  }

  async function handleNext() {
    if (currentIndex + 1 < questions.length) {
      setCurrentIndex((index) => index + 1);
      setSelectedAnswer("");
      setAnswerResult(null);
      setFollowUpSelected("");
      setFollowUpResult(null);
      setHint("");
      setHintUsed(false);
      return;
    }

    await handleComplete();
  }

  async function handleComplete() {
    if (!attemptId) return;

    setSubmitting(true);
    setError("");

    try {
      const data = await completeAssessment(attemptId);
      setResult(data);
    } catch (err) {
      setError(
        err instanceof Error ? err.message : "Could not complete assessment."
      );
    } finally {
      setSubmitting(false);
    }
  }

  if (loading) {
    return (
      <main className="flex min-h-screen items-center justify-center">
        <p className="text-gray-500">Preparing your assessment...</p>
      </main>
    );
  }

  if (error && questions.length === 0) {
    return (
      <main className="flex min-h-screen flex-col items-center justify-center p-6">
        <p className="mb-4 text-red-600">{error}</p>
        <button
          onClick={() => router.push("/learning")}
          className="rounded-xl bg-blue-600 px-5 py-3 text-white"
        >
          Back to learning areas
        </button>
      </main>
    );
  }

  if (result) {
    return (
      <main className="min-h-screen bg-slate-50 px-5 py-12">
        <div className="mx-auto max-w-2xl rounded-3xl bg-white p-8 shadow-sm">
          <div className="text-center">
            <div className="mx-auto mb-4 flex h-16 w-16 items-center justify-center rounded-full bg-green-100 text-3xl">
              ✓
            </div>
            <h1 className="text-3xl font-bold text-slate-900">
              Assessment completed!
            </h1>
            <p className="mt-2 text-slate-500">
              Here is your learning performance.
            </p>
            <div className="my-8">
              <p className="text-6xl font-bold text-blue-600">
                {result.score_percentage}%
              </p>
              <p className="mt-2 text-slate-500">MCQ score</p>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div className="rounded-2xl bg-slate-50 p-5">
              <p className="text-sm text-slate-500">Correct answers</p>
              <p className="mt-2 text-2xl font-bold">
                {result.correct_answers}/{result.total_questions}
              </p>
            </div>
            <div className="rounded-2xl bg-slate-50 p-5">
              <p className="text-sm text-slate-500">Understanding checks</p>
              <p className="mt-2 text-2xl font-bold">
                {result.follow_up_questions_verified}
              </p>
            </div>
          </div>

          <div className="mt-5 rounded-2xl border border-blue-100 bg-blue-50 p-5">
            <p className="text-sm text-blue-700">Overall skill mastery</p>
            <p className="mt-2 text-3xl font-bold text-blue-900">
              {result.mastery.overall_mastery}%
            </p>
            <p className="mt-1 font-medium text-blue-800">
              {result.mastery.mastery_level}
            </p>
          </div>

          <button
            onClick={() => router.push("/student")}
            className="mt-8 w-full rounded-xl bg-blue-600 px-5 py-3 font-semibold text-white hover:bg-blue-700"
          >
            Return to dashboard
          </button>
        </div>
      </main>
    );
  }

  if (!currentQuestion) {
    return <p className="p-10">No questions available.</p>;
  }

  const progress = ((currentIndex + 1) / questions.length) * 100;
  const followUpOptions = answerResult?.follow_up_options ?? null;

  return (
    <main className="min-h-screen bg-slate-50 px-5 py-10">
      <div className="mx-auto max-w-3xl">
        <button
          onClick={() => router.push("/learning")}
          className="mb-8 text-sm font-medium text-slate-500 hover:text-blue-600"
        >
          ← Back to learning areas
        </button>

        <div className="mb-8">
          <div className="flex items-center justify-between">
            <span className="text-sm font-semibold text-blue-600">
              HTML & CSS Assessment
            </span>
            <span className="text-sm text-slate-500">
              Question {currentIndex + 1} of {questions.length}
            </span>
          </div>
          <div className="mt-3 h-2 overflow-hidden rounded-full bg-slate-200">
            <div
              className="h-full rounded-full bg-blue-600 transition-all"
              style={{ width: `${progress}%` }}
            />
          </div>
        </div>

        <div className="rounded-3xl border border-slate-200 bg-white p-7 shadow-sm sm:p-10">
          <div className="mb-6 flex items-center justify-between">
            <span className="rounded-full bg-blue-50 px-3 py-1 text-xs font-semibold text-blue-700">
              {currentQuestion.difficulty}
            </span>
            <span className="text-xs text-slate-400">Multiple choice</span>
          </div>

          <h1 className="text-xl font-bold leading-relaxed text-slate-900 sm:text-2xl">
            {currentQuestion.question_text}
          </h1>

          <div className="mt-8 space-y-3">
            {Object.entries(currentQuestion.options).map(([key, value]) => {
              const selected = selectedAnswer === key;

              return (
                <button
                  key={key}
                  disabled={!!answerResult || submitting}
                  onClick={() => setSelectedAnswer(key)}
                  className={`flex w-full items-center gap-4 rounded-xl border p-4 text-left transition ${
                    selected
                      ? "border-blue-600 bg-blue-50"
                      : "border-slate-200 hover:border-blue-300"
                  } disabled:cursor-not-allowed`}
                >
                  <span
                    className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-lg font-semibold ${
                      selected
                        ? "bg-blue-600 text-white"
                        : "bg-slate-100 text-slate-700"
                    }`}
                  >
                    {key}
                  </span>
                  <span className="text-sm font-medium text-slate-800">
                    {value}
                  </span>
                </button>
              );
            })}
          </div>

          {!answerResult && (
            <div className="mt-6">
              {hint ? (
                <div className="rounded-xl border border-amber-200 bg-amber-50 p-4">
                  <p className="text-sm font-semibold text-amber-800">Hint</p>
                  <p className="mt-1 text-sm text-amber-900">{hint}</p>
                </div>
              ) : (
                <button
                  type="button"
                  onClick={handleShowHint}
                  disabled={hintLoading || submitting}
                  className="text-sm font-semibold text-amber-700 hover:text-amber-800 disabled:opacity-50"
                >
                  {hintLoading ? "Loading hint..." : "Need a hint?"}
                </button>
              )}
            </div>
          )}

          {error && <p className="mt-4 text-sm text-red-600">{error}</p>}

          {!answerResult && (
            <button
              onClick={handleAnswerSubmit}
              disabled={!selectedAnswer || submitting}
              className="mt-8 w-full rounded-xl bg-blue-600 px-5 py-3 font-semibold text-white hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-50"
            >
              {submitting ? "Checking answer..." : "Submit answer"}
            </button>
          )}

          {answerResult && (
            <div
              className={`mt-8 rounded-2xl p-5 ${
                answerResult.is_correct ? "bg-green-50" : "bg-amber-50"
              }`}
            >
              <h3
                className={`font-bold ${
                  answerResult.is_correct ? "text-green-800" : "text-amber-800"
                }`}
              >
                {answerResult.is_correct ? "Correct!" : "Not quite!"}
              </h3>

              <p className="mt-2 text-sm text-slate-700">
                {answerResult.explanation}
              </p>

              {answerResult.follow_up_question && (
                <div className="mt-6 border-t border-slate-200 pt-5">
                  <h3 className="font-bold text-slate-900">
                    Understanding check
                  </h3>
                  <p className="mt-2 text-sm text-slate-700">
                    {answerResult.follow_up_question}
                  </p>

                  {!followUpResult && (
                    <>
                      {followUpOptions && Object.keys(followUpOptions).length > 0 ? (
                        <div className="mt-4 space-y-3">
                          {Object.entries(followUpOptions).map(([key, value]) => {
                            const selected = followUpSelected === key;

                            return (
                              <button
                                key={key}
                                type="button"
                                disabled={submitting}
                                onClick={() => setFollowUpSelected(key)}
                                className={`flex w-full items-center gap-4 rounded-xl border p-4 text-left transition ${
                                  selected
                                    ? "border-blue-600 bg-blue-50"
                                    : "border-slate-200 bg-white hover:border-blue-300"
                                } disabled:cursor-not-allowed`}
                              >
                                <span
                                  className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-lg font-semibold ${
                                    selected
                                      ? "bg-blue-600 text-white"
                                      : "bg-slate-100 text-slate-700"
                                  }`}
                                >
                                  {key}
                                </span>
                                <span className="text-sm font-medium text-slate-800">
                                  {value}
                                </span>
                              </button>
                            );
                          })}
                        </div>
                      ) : (
                        <p className="mt-4 rounded-xl bg-amber-50 p-3 text-sm text-amber-800">
                          Follow-up answer choices were not returned by the
                          server. Please check that the question bank has been
                          migrated and reseeded.
                        </p>
                      )}

                      <button
                        onClick={handleFollowUpSubmit}
                        disabled={!followUpSelected || submitting || !followUpOptions}
                        className="mt-3 w-full rounded-xl bg-slate-900 px-5 py-3 font-semibold text-white disabled:opacity-50"
                      >
                        {submitting ? "Checking..." : "Submit understanding check"}
                      </button>
                    </>
                  )}

                  {followUpResult && (
                    <div className="mt-4 rounded-xl bg-white p-4">
                      <p
                        className={`font-semibold ${
                          followUpResult.is_correct
                            ? "text-green-700"
                            : "text-amber-700"
                        }`}
                      >
                        {followUpResult.is_correct
                          ? "Understanding verified!"
                          : "Keep practising!"}
                      </p>
                      <p className="mt-1 text-sm text-slate-600">
                        {followUpResult.message}
                      </p>
                    </div>
                  )}
                </div>
              )}

              {(!answerResult.follow_up_question || followUpResult) && (
                <button
                  onClick={handleNext}
                  disabled={submitting}
                  className="mt-6 w-full rounded-xl bg-blue-600 px-5 py-3 font-semibold text-white hover:bg-blue-700 disabled:opacity-50"
                >
                  {submitting
                    ? "Finishing..."
                    : currentIndex + 1 === questions.length
                      ? "Complete assessment"
                      : "Next question"}
                </button>
              )}
            </div>
          )}
        </div>
      </div>
    </main>
  );
}

export default function AssessmentPage() {
  return (
    <Suspense
      fallback={
        <div className="flex min-h-screen items-center justify-center">
          Loading assessment...
        </div>
      }
    >
      <QuizContent />
    </Suspense>
  );
}
