
"use client";

import {
  ArrowRight,
  BookOpen,
  Brain,
  Code2,
  Layers3,
  LayoutDashboard,
  Sparkles,
  Target,
  Zap,
  Menu,
  X,
} from "lucide-react";

import { useState } from "react";
import Link from "next/link";

const htmlSkills = [
  {
    number: "01",
    title: "HTML Fundamentals",
    description:
      "Understand tags, elements and the structure of a webpage.",
    icon: Code2,
  },
  {
    number: "02",
    title: "HTML Text & Links",
    description:
      "Explore headings, paragraphs, hyperlinks and images.",
    icon: BookOpen,
  },
  {
    number: "03",
    title: "HTML Lists & Forms",
    description:
      "Learn lists, forms and different input elements.",
    icon: Layers3,
  },
];

const cssSkills = [
  {
    number: "04",
    title: "CSS Fundamentals",
    description:
      "Learn selectors, classes, IDs and CSS syntax.",
    icon: Target,
  },
  {
    number: "05",
    title: "Styling & Box Model",
    description:
      "Master colours, typography, spacing and borders.",
    icon: Sparkles,
  },
  {
    number: "06",
    title: "Layout & Positioning",
    description:
      "Discover Flexbox, display properties and positioning.",
    icon: LayoutDashboard,
  },
];

function SkillCard({
  skill,
}: {
  skill: (typeof htmlSkills)[number];
}) {
  const Icon = skill.icon;

  return (
    <div className="skill-card group">
      <div className="flex items-start justify-between">
        <div className="skill-icon">
          <Icon size={22} />
        </div>
        <span className="skill-number">{skill.number}</span>
      </div>

      <h3>{skill.title}</h3>
      <p>{skill.description}</p>

      <div className="mt-5 flex items-center gap-2 text-sm font-semibold text-blue-600">
        Explore topic
        <ArrowRight
          size={16}
          className="transition-transform group-hover:translate-x-1"
        />
      </div>
    </div>
  );
}

export default function Home() {
  const [menuOpen, setMenuOpen] = useState(false);

  return (
    <main className="min-h-screen bg-[#F8FAFC] text-slate-900">

      {/* NAVIGATION */}

      <nav className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-5">

          <Link href="/" className="flex items-center gap-2">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-blue-600 text-white">
              <Code2 size={23} />
            </div>

            <span className="text-xl font-extrabold tracking-tight">
              Code<span className="text-blue-600">Tutor</span>
            </span>
          </Link>

          <div className="hidden items-center gap-9 text-sm font-medium text-slate-600 md:flex">
            <a href="#learning" className="hover:text-blue-600">
              Learning areas
            </a>
            <a href="#how-it-works" className="hover:text-blue-600">
              How it works
            </a>
            <a href="#about" className="hover:text-blue-600">
              About
            </a>
          </div>

          <div className="hidden items-center gap-3 md:flex">
            <Link
              href="/login"
              className="rounded-xl px-5 py-2.5 text-sm font-semibold text-slate-700 hover:bg-slate-100"
            >
              Log in
            </Link>

            <Link
              href="/register"
              className="rounded-xl bg-blue-600 px-5 py-2.5 text-sm font-semibold text-white shadow-sm hover:bg-blue-700"
            >
              Get started
            </Link>
          </div>

          <button
            onClick={() => setMenuOpen(!menuOpen)}
            className="md:hidden"
            aria-label="Toggle navigation"
          >
            {menuOpen ? <X /> : <Menu />}
          </button>
        </div>

        {menuOpen && (
          <div className="flex flex-col gap-4 border-t border-slate-200 px-6 py-5 md:hidden">
            <a href="#learning" onClick={() => setMenuOpen(false)}>
              Learning areas
            </a>
            <a href="#how-it-works" onClick={() => setMenuOpen(false)}>
              How it works
            </a>
            <Link href="/login">Log in</Link>
            <Link href="/register" className="font-semibold text-blue-600">
              Get started
            </Link>
          </div>
        )}
      </nav>


      {/* HERO */}

      <section className="mx-auto grid max-w-7xl items-center gap-16 px-6 py-20 lg:grid-cols-2 lg:py-28">

        <div>
          <div className="mb-7 inline-flex items-center gap-2 rounded-full border border-blue-100 bg-blue-50 px-4 py-2 text-sm font-semibold text-blue-700">
            <Sparkles size={16} />
            Your personal learning companion
          </div>

          <h1 className="max-w-2xl text-5xl font-extrabold leading-tight tracking-tight text-slate-950 md:text-6xl">
            Learn to code.
            <br />
            <span className="text-blue-600">
              Understand deeply.
            </span>
          </h1>

          <p className="mt-7 max-w-xl text-lg leading-8 text-slate-600">
            Learn HTML and CSS through personalised quizzes,
            intelligent feedback and adaptive practice.
            Build your knowledge one concept at a time.
          </p>

          <div className="mt-9 flex flex-wrap gap-4">
            <Link
              href="/register"
              className="inline-flex items-center gap-2 rounded-xl bg-blue-600 px-7 py-4 font-semibold text-white shadow-lg shadow-blue-200 transition hover:-translate-y-0.5 hover:bg-blue-700"
            >
              Start learning
              <ArrowRight size={19} />
            </Link>

            <a
              href="#learning"
              className="rounded-xl border border-slate-300 bg-white px-7 py-4 font-semibold text-slate-700 transition hover:bg-slate-50"
            >
              Explore topics
            </a>
          </div>

          <div className="mt-10 flex flex-wrap gap-7 text-sm text-slate-500">
            <span>✓ Learn at your own pace</span>
            <span>✓ Personalised feedback</span>
          </div>
        </div>


        {/* HERO VISUAL */}

        <div className="relative">
          <div className="absolute -left-8 -top-8 h-40 w-40 rounded-full bg-blue-200/50 blur-3xl" />
          <div className="absolute -bottom-8 -right-8 h-40 w-40 rounded-full bg-indigo-200/50 blur-3xl" />

          <div className="relative rounded-3xl border border-slate-200 bg-white p-7 shadow-2xl shadow-slate-200/70">

            <div className="flex items-center justify-between border-b border-slate-100 pb-5">
              <div>
                <p className="text-sm font-semibold text-slate-900">
                  Your learning journey
                </p>
                <p className="mt-1 text-xs text-slate-500">
                  A personalised learning experience
                </p>
              </div>

              <div className="rounded-xl bg-blue-50 p-3 text-blue-600">
                <Brain size={23} />
              </div>
            </div>

            <div className="mt-7 rounded-2xl bg-slate-50 p-5">
              <div className="flex items-center justify-between">
                <span className="text-sm font-semibold text-slate-700">
                  Learning focus
                </span>
                <span className="rounded-full bg-green-100 px-3 py-1 text-xs font-semibold text-green-700">
                  Example
                </span>
              </div>

              <h3 className="mt-3 text-xl font-bold">
                HTML Fundamentals
              </h3>

              <p className="mt-2 text-sm leading-6 text-slate-500">
                Build a strong foundation in HTML elements and document structure.
              </p>

              <div className="mt-5 h-2 overflow-hidden rounded-full bg-slate-200">
                <div className="h-full w-3/5 rounded-full bg-blue-600" />
              </div>

              <p className="mt-2 text-xs text-slate-500">
                Illustrative progress preview
              </p>
            </div>

            <div className="mt-5 grid grid-cols-2 gap-4">
              <div className="rounded-2xl border border-slate-100 p-4">
                <BookOpen className="text-blue-600" />
                <p className="mt-3 text-2xl font-bold">06</p>
                <p className="text-xs text-slate-500">
                  Learning areas
                </p>
              </div>

              <div className="rounded-2xl border border-slate-100 p-4">
                <Zap className="text-amber-500" />
                <p className="mt-3 text-2xl font-bold">Adaptive</p>
                <p className="text-xs text-slate-500">
                  Learning approach
                </p>
              </div>
            </div>

          </div>
        </div>
      </section>


      {/* LEARNING AREAS */}

      <section id="learning" className="bg-white py-24">
        <div className="mx-auto max-w-7xl px-6">

          <div className="max-w-2xl">
            <p className="text-sm font-bold uppercase tracking-widest text-blue-600">
              Learning areas
            </p>

            <h2 className="mt-4 text-4xl font-extrabold tracking-tight">
              Everything you need to build your foundation.
            </h2>

            <p className="mt-5 leading-7 text-slate-500">
              Six structured learning areas take you from basic HTML
              concepts to modern CSS layouts.
            </p>
          </div>

          <div className="mt-14">
            <h3 className="mb-6 text-xl font-bold">HTML development</h3>

            <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-3">
              {htmlSkills.map((skill) => (
                <SkillCard key={skill.number} skill={skill} />
              ))}
            </div>
          </div>

          <div className="mt-14">
            <h3 className="mb-6 text-xl font-bold">CSS development</h3>

            <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-3">
              {cssSkills.map((skill) => (
                <SkillCard key={skill.number} skill={skill} />
              ))}
            </div>
          </div>

        </div>
      </section>


      {/* HOW IT WORKS */}

      <section id="how-it-works" className="py-24">
        <div className="mx-auto max-w-7xl px-6">

          <div className="mx-auto max-w-2xl text-center">
            <p className="text-sm font-bold uppercase tracking-widest text-blue-600">
              How it works
            </p>

            <h2 className="mt-4 text-4xl font-extrabold tracking-tight">
              More than just another quiz.
            </h2>

            <p className="mt-5 leading-7 text-slate-500">
              CodeTutor focuses on understanding, not just getting
              the right answer.
            </p>
          </div>

          <div className="mt-14 grid gap-8 md:grid-cols-3">

            {[
              {
                icon: BookOpen,
                title: "Learn",
                description:
                  "Explore concepts through structured learning activities.",
              },
              {
                icon: Target,
                title: "Understand",
                description:
                  "Answer questions and complete follow-up understanding checks.",
              },
              {
                icon: Brain,
                title: "Improve",
                description:
                  "Receive adaptive practice and feedback based on your performance.",
              },
            ].map((item, index) => {
              const Icon = item.icon;

              return (
                <div
                  key={item.title}
                  className="rounded-2xl border border-slate-200 bg-white p-8"
                >
                  <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-blue-50 text-blue-600">
                    <Icon size={24} />
                  </div>

                  <p className="mt-7 text-sm font-bold text-blue-600">
                    STEP 0{index + 1}
                  </p>

                  <h3 className="mt-2 text-xl font-bold">
                    {item.title}
                  </h3>

                  <p className="mt-3 leading-7 text-slate-500">
                    {item.description}
                  </p>
                </div>
              );
            })}

          </div>
        </div>
      </section>


      {/* CTA */}

      <section id="about" className="px-6 pb-24">
        <div className="mx-auto max-w-7xl rounded-3xl bg-slate-950 px-8 py-16 text-center text-white md:px-20">

          <h2 className="text-3xl font-extrabold md:text-4xl">
            Ready to start your learning journey?
          </h2>

          <p className="mx-auto mt-5 max-w-xl leading-7 text-slate-300">
            Develop your HTML and CSS knowledge with a learning
            experience that adapts to your understanding.
          </p>

          <Link
            href="/register"
            className="mt-8 inline-flex items-center gap-2 rounded-xl bg-blue-600 px-7 py-4 font-semibold text-white hover:bg-blue-700"
          >
            Get started
            <ArrowRight size={19} />
          </Link>

        </div>
      </section>


      {/* FOOTER */}

      <footer className="border-t border-slate-200 bg-white py-8">
        <div className="mx-auto flex max-w-7xl flex-col items-center justify-between gap-4 px-6 md:flex-row">

          <div className="font-extrabold">
            Code<span className="text-blue-600">Tutor</span>
          </div>

          <p className="text-sm text-slate-500">
            Adaptive HTML & CSS Intelligent Tutoring System
          </p>

          <p className="text-xs text-slate-400">
            © 2026 CodeTutor
          </p>

        </div>
      </footer>

    </main>
  );
}
