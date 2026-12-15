"""AI Essay Word Count Coach - analyse writing and coach toward a target."""
import re
from collections import Counter
from dataclasses import dataclass
@dataclass
class EssayStats:
    words: int; sentences: int; paragraphs: int; avg_sentence_length: float
    unique_words: int; vocab_diversity: float; longest_sentence: int; reading_time_min: float
class EssayCoach:
    STOP={"the","a","an","and","or","but","of","to","in","is","are","was","were","for","on","with","as","by","at","it","this","that"}
    def __init__(self,text,target_words=500):
        self.text=text.strip(); self.target=target_words
    def words(self): return re.findall(r"[A-Za-z']+",self.text.lower())
    def sentences(self): return [s.strip() for s in re.split(r"[.!?]+",self.text) if s.strip()]
    def stats(self):
        w=self.words(); s=self.sentences()
        paras=[p for p in self.text.split("\n\n") if p.strip()] or [self.text]
        lengths=[len(re.findall(r"[A-Za-z']+",x)) for x in s] or [0]
        return EssayStats(len(w),len(s),len(paras),round(len(w)/max(len(s),1),2),
            len(set(w)),round(len(set(w))/max(len(w),1),3),max(lengths),round(len(w)/200,2))
    def top_words(self,n=5):
        return Counter(w for w in self.words() if w not in self.STOP and len(w)>2).most_common(n)
    def repeated_starts(self):
        starts=[s.split()[0].lower() for s in self.sentences() if s.split()]
        return [(w,c) for w,c in Counter(starts).items() if c>2]
    def readability(self):
        avg=self.stats().avg_sentence_length
        if avg<12: return "Easy - short, punchy sentences"
        if avg<20: return "Balanced - ideal for school essays"
        if avg<28: return "Dense - consider splitting long sentences"
        return "Very dense - many sentences need splitting"
    def coaching(self):
        st=self.stats(); tips=[]; diff=self.target-st.words
        if diff>0: tips.append(f"Add about {diff} words (~{max(1,diff//25)} sentences): expand an example or add a counter-point.")
        elif diff<0: tips.append(f"Cut about {-diff} words: trim repetition and merge short sentences.")
        else: tips.append("Exactly on target word count. Well done!")
        if st.vocab_diversity<0.45: tips.append("Vocabulary is repetitive - use synonyms for your top words.")
        if st.longest_sentence>35: tips.append(f"Longest sentence is {st.longest_sentence} words - split it.")
        if st.paragraphs<3 and st.words>200: tips.append("Use at least 3 paragraphs: introduction, body, conclusion.")
        for w,c in self.repeated_starts(): tips.append(f"{c} sentences start with '{w}' - vary openings.")
        return tips or ["Structure looks healthy. Proofread once aloud."]
    def report(self):
        st=self.stats(); print("=== AI Essay Word Count Coach ===")
        print(f"Words: {st.words} / target {self.target} ({round(st.words/self.target*100)}%)")
        print(f"Sentences: {st.sentences} | Paragraphs: {st.paragraphs}")
        print(f"Avg sentence length: {st.avg_sentence_length} words")
        print(f"Unique words: {st.unique_words} | Diversity: {st.vocab_diversity}")
        print(f"Reading time: ~{st.reading_time_min} min | Readability: {self.readability()}")
        print("Top content words:",", ".join(f"{w}({c})" for w,c in self.top_words()))
        print("\nCoaching tips:")
        for t in self.coaching(): print(" -",t)
SAMPLE="""Artificial intelligence is changing how students learn every day. Smart tools can explain difficult topics in simple language. They can also create practice questions matched to a student's level.

However, technology should support thinking, not replace it. Students must still read, write and solve problems themselves. When used wisely, AI becomes a patient tutor available at any hour. It helps learners build confidence step by step.

In conclusion, the future of education will combine human teachers with intelligent tools. That partnership can make quality learning available to everyone."""
if __name__=="__main__":
    EssayCoach(SAMPLE,target_words=200).report()

# ---------------------------------------------------------------------------
# Learning notes
# ---------------------------------------------------------------------------
# This project is intentionally pure standard-library Python so it runs
# anywhere with Python 3.x and no pip installs.
#
# Ideas to extend it:
#   1. Replace the built-in demo data with your own school examples.
#   2. Add input() prompts to turn the demo into an interactive tool.
#   3. Save results to a text or JSON file for revision notes.
#   4. Add unit tests for the core calculation / logic functions.
#   5. Build a small menu that lets the user choose a mode.
#
# Concepts practised here:
#   - Classes and dataclasses for clean data modelling
#   - Functions with a single clear responsibility
#   - List/dict comprehensions and formatted string output
#   - Deterministic demo data so output is reproducible
#
#
# Study tip: read the code top to bottom once, then change one
# demo value and predict the new output before running it again.
# Predicting output is one of the fastest ways to learn Python.
#
# Common beginner mistakes to watch for:
#   - Forgetting a colon after def / class / if / for lines
#   - Mixing tabs and spaces for indentation
#   - Using a variable before assigning it a value
#   - Forgetting parentheses when calling a function
#
# If you get an error, read the last line of the traceback first:
# it names the error type, and the line number points to the cause.
# Fix one error at a time and re-run after each small change.
#
# Keep experimenting - small daily projects build real skill.
# Author: Shabd Vyas - AI Engineer (https://shabdvyas.in)
# ---------------------------------------------------------------------------
