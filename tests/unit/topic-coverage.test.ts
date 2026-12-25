import { describe, expect, it } from "vitest";
import { topicsWithoutQuestions } from "@/lib/topic-coverage";

const topic = (id: string, parentId: string | null, questions: number) => ({ id, parentId, questions });
const empty = (...topics: ReturnType<typeof topic>[]) => topicsWithoutQuestions(topics).map((t) => t.id);

describe("topicsWithoutQuestions", () => {
  it("counts a main topic as covered when one of its subtopics has questions", () => {
    expect(empty(topic("algebra", null, 0), topic("linear", "algebra", 5), topic("binary", "algebra", 0))).toEqual(["binary"]);
  });
  it("still lists an empty subtopic when only the main topic has questions", () => {
    expect(empty(topic("sets", null, 2), topic("venn", "sets", 0))).toEqual(["venn"]);
  });
  it("lists a main topic and its subtopics when none of them has questions", () => {
    expect(empty(topic("calculus", null, 0), topic("limits", "calculus", 0))).toEqual(["calculus", "limits"]);
  });
  it("doesn't let one main topic cover another", () => {
    expect(empty(topic("a", null, 0), topic("b", null, 0), topic("b1", "b", 1))).toEqual(["a"]);
  });
});
