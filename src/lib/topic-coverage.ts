type TopicCount = { id: string; parentId: string | null; questions: number };

/**
 * Topics that still need questions. A main topic counts as covered when any of its subtopics has questions,
 * because questions are normally attached to subtopics.
 */
export function topicsWithoutQuestions<T extends TopicCount>(topics: T[]): T[] {
  const covered = new Set<string>();
  for (const t of topics) {
    if (t.questions === 0) continue;
    covered.add(t.id);
    if (t.parentId) covered.add(t.parentId);
  }
  return topics.filter((t) => !covered.has(t.id));
}
