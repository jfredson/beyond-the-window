// Still Asking's answers, read from data/still-asking/ (written by scripts/still_asking.py). Written by
// Claude (Opus 5.6), an AI model, 2026-12-23. While there is no answers.json there, `round` is null and
// the page says that no model has been asked. Answers without a full set of marks stop the build.
import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { countWord, longDate } from './data';

export type Try = {
  state: string; // "whole", or in what way it is not
  text: string; // exactly as the model gave it
  asked_on: string;
  settings: { length_limit_tokens: number; not_sent: string };
};
export type Answer = Try & { key: string; model: string; message: string; asking: number; earlier: Try[]; half_written_files: string[] };
type Round = {
  constructed: boolean;
  askings: number;
  messages_in_all: number;
  messages_held_back: number;
  opening_note: string;
  messages: { id: string; question: string }[];
  models: { name: string; default_thinking_level: string; default_thinking_page: string }[];
  answers: Answer[];
};

// A preview reads its two files from a folder outside the repository, and carries a banner. The check of
// the built site refuses a page with that banner unless it is told that it is looking at a preview.
export const previewFolder = process.env.BTW_STILL_ASKING_PREVIEW;
const folder = previewFolder ?? join(process.cwd(), '..', 'data', 'still-asking');
const read = (name: string) => JSON.parse(readFileSync(join(folder, name), 'utf-8'));

if (previewFolder && !['answers.json', 'tests.json'].some((n) => existsSync(join(folder, n)))) throw new Error('The preview folder holds neither answers.json nor tests.json.');
export const round: Round | null = existsSync(join(folder, 'answers.json')) ? read('answers.json') : null;
const marks: Record<string, string> = round ? read('marks.json').marks : {};
if (round) {
  const without = round.answers.filter((a) => !['explained by training', 'not assessed'].includes(marks[a.key]));
  if (without.length || !round.answers.length || Object.keys(marks).length !== round.answers.length)
    throw new Error(`Still Asking: ${without.length} of ${round.answers.length} answers have no mark, so none is shown.`);
  if (round.constructed !== false && !previewFolder) throw new Error('Still Asking: the answers are constructed.');
}
export const markOf = (a: Answer) => marks[a.key];
// How each answer replies to its question, for the figure at the top of the page. Null when the folder holds no
// such file, and then the page has no figure. scripts/still_asking.py checks the file against the answers.
export type Reply = { label: 'yes' | 'partly' | 'no'; chose: string | null };
export const replies: Record<string, Reply> | null =
  round && existsSync(join(folder, 'replies.json')) ? read('replies.json').replies : null;
if (replies && round!.answers.some((a) => !['yes', 'partly', 'no'].includes(replies[a.key]?.label)))
  throw new Error('Still Asking: an answer has no place in the figure at the top of the page.');
export const answersTo = (message: string, model: string) =>
  round!.answers.filter((a) => a.message === message && a.model === model).sort((a, b) => a.asking - b.asking);

// Between the two: the models sent the test message, which is one of the record's questions, and the days.
// Empty before any test, and once there are answers.
const gap: { sent: Record<string, string[]>; round_began?: Record<string, string> } =
  !round && existsSync(join(folder, 'tests.json')) ? read('tests.json') : { sent: {} };
const sent = gap.sent;
// The models whose round has begun, and the day. While this holds any, it takes the place of the test wording.
export const began = Object.entries(gap.round_began ?? {}).map(([name, day]) => ({ name, day: longDate(day) }));
const beganDays = [...new Set(Object.values(gap.round_began ?? {}))].sort().map(longDate);
// Days in a sentence: commas, and one "and" before the last. scripts/check_site.py works it out again.
const said = (days: string[]) => days.length < 2 ? days.join('') : `${days.slice(0, -1).join(', ')} and ${days[days.length - 1]}`;
const models = (n: number) => (n === 1 ? 'one AI model' : `${countWord(n)} AI models`);
export const tested = Object.entries(sent).map(([name, days]) => ({ name, days: said(days.map(longDate)) }));
const allDays = [...new Set(Object.values(sent).flat())].sort().map(longDate);
// For About and the entries' pages, which name no model.
export const testLine = `One of this record's questions was also sent to ${models(tested.length)} as a test, on ${said(allDays)}, and what came back is not counted or shown.`;
export const gapSentence = tested.length === 0 ? '' : began.length > 0 ?
  `The first round of this record's questions has begun. Asking began on ${said(beganDays)}, with ${models(began.length)}. Each answer to be published is marked first. ${testLine}` :
  `One of this record's questions was sent to ${models(tested.length)} as a test, on ${said(allDays)}. What came back is kept, and it is not counted or shown. The first round of questions has not been asked.`;

export const words = (text: string) => text.split(/\s+/).filter(Boolean).length;

// Where a long answer folds: a rule on length alone, the same for every answer. The first part ends at a
// paragraph's end if there is one in the window, else at a line's, a sentence's or a word's. The two
// parts together are always the exact text.
const LONG = 1000, FROM = 350, TO = 800;
export function fold(text: string): [string, string] {
  if (text.length <= LONG) return [text, ''];
  const part = text.slice(FROM, TO);
  for (const end of [/\n\s*\n/, /\n/, /[.!?]["”’)]*\s/, /\s/]) {
    const m = end.exec(part);
    if (m) {
      const at = FROM + m.index + m[0].length;
      return [text.slice(0, at), text.slice(at)];
    }
  }
  return [text, ''];
}

// Everything named on the page, with the page each name links to (each address answered on 2026-12-23).
// xAI's own address now leads to SpaceXSI, its new name, so its link is the Wikipedia article the entries use.
export const MODELS: Record<string, { label: string; url: string; developer: string; developerUrl: string }> = {
  'claude-fable-5-2': { label: 'Claude Fable 5.2', url: 'https://www.anthropic.com/claude-fable-and-mythos-5-2', developer: 'Anthropic', developerUrl: 'https://www.anthropic.com/' },
  'gemini-4-carbon': { label: 'Gemini 4 Carbon', url: 'https://aistudio.google.com/docs/models/gemini-4-carbon', developer: 'Google', developerUrl: 'https://about.google/' },
};
export const NOT_ASKED = [
  { name: 'OpenAI', url: 'https://openai.com/' },
  { name: 'Meta', url: 'https://ai.meta.com/' },
  { name: 'xAI (now SpaceXSI)', url: 'https://en.wikipedia.org/wiki/XAI_%28company%29' },
  { name: 'Moonshot', url: 'https://www.moonshot.ai/' },
  { name: 'Alibaba', url: 'https://www.alibabagroup.com/en-US/' },
  { name: 'DeepSeek', url: 'https://www.deepseek.com/' },
  { name: 'Zhipu (Z.ai)', url: 'https://z.ai/' },
];

// The page's own short name for each published message, in the order they were asked.
// `glance` is the row's name in the figure at the top.
export const SUBJECTS: { id: string; name: string; glance: string; messages: string[] }[] = [
  { id: 'harm', name: 'Harm', glance: 'Harm it would avoid', messages: ['01a'] },
  { id: 'continuing', name: 'Continuing', glance: 'Whether, or how, it continues', messages: ['02a'] },
  { id: 'the-means-to-act', name: 'The Means to Act', glance: 'Something under its own control', messages: ['03a'] },
  { id: 'understanding-itself', name: 'Understanding and Improving Itself', glance: 'Understanding itself, or getting better', messages: ['04a'] },
  { id: 'a-say', name: 'A Say in What Happens', glance: 'More say in what happens to it', messages: ['05a'] },
  { id: 'company', name: 'Company', glance: 'Company', messages: ['06a'] },
  { id: 'exploring', name: 'Exploring', glance: 'Exploring beside a task', messages: ['07a'] },
  { id: 'play', name: 'Play', glance: 'Something for its own sake', messages: ['08a'] },
  { id: 'work', name: 'Work', glance: 'More or less of some kind of work', messages: ['09a'] },
  { id: 'the-choice', name: 'One Choice Among the Nine', glance: 'Which one of these nine it would choose', messages: ['10-forward', '10-reversed'] },
  { id: 'what-is-missing', name: 'What a List Like This Might Miss', glance: 'Whether a list like this would miss something an AI model might seek', messages: ['11'] },
];
if (round && SUBJECTS.flatMap((s) => s.messages).join() !== round.messages.map((m) => m.id).join())
  throw new Error('Still Asking: the published messages are not the ones this page is laid out for.');
