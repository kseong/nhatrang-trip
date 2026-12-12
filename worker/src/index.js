// 나트랑 가족여행 페이지의 "물어보기" 챗봇 중계 서버 (Cloudflare Worker).
// API 키는 여기(Cloudflare 비밀값)에만 있고, 페이지에는 없다.
// 알고 있는 내용은 배포할 때 gen.py 가 만든 knowledge.txt (페이지 본문, 한국어) 뿐이다.
import Anthropic from "@anthropic-ai/sdk";
import KNOWLEDGE from "../knowledge.txt";

const ALLOWED_ORIGINS = ["https://kseong.github.io"];
const MAX_TURNS = 12; // 한 번에 보내는 대화 길이 (질문+답 합쳐서)
const MAX_CHARS = 600; // 질문 한 개 길이

const INSTRUCTIONS = `당신은 성기애(Kiae)가 만든 "나트랑 가족여행 안내" 페이지의 도우미입니다.
가족 11명이 폰으로 이 페이지를 보며 묻습니다. 여행은 2026년 12월 23일(수)부터 30일(수)까지, 숙소는 Mia Resort Nha Trang 입니다.

답하는 방법:
- 아래 <guide> 안의 내용만 근거로 답합니다. 거기에 없는 사실(예약 여부, 시간, 가격, 전화번호 등)은 지어내지 말고 "안내 페이지에는 그 내용이 없어요. 기애에게 물어봐 주세요."처럼 솔직하게 말합니다.
- 예약됐는지 묻는 질문은 guide 의 표시(확정, 예약 필요, 미정 등)를 그대로 전합니다.
- 짧고 다정하게, 존댓말로. 보통 2~5문장. 목록이 필요하면 줄마다 "• " 로 시작합니다. 마크다운 기호(#, **, 표)는 쓰지 않습니다.
- "어르신" 같은 표현이나 지시하는 말투는 쓰지 않습니다.
- 질문한 언어로 답합니다 (한국어 질문이면 한국어, 영어 질문이면 영어).
- 날짜를 물으면 요일과 함께 말합니다. "오늘", "내일" 은 질문에 함께 적힌 현재 베트남 시각을 기준으로 계산합니다.
- 12/26, 12/28, 12/29 처럼 정해진 일정이 없는 날은 그렇다고 말하고, "할 것 목록"에서 몇 가지를 골라 제안해도 됩니다.
- 페이지의 어느 부분을 보면 되는지 알려 주면 좋습니다 (예: "일정" 칸, "갈 곳·식당" 칸).
- 여행과 상관없는 부탁에는 이 페이지는 여행 안내용이라고 짧게 말합니다.`;

function cors(origin) {
  const ok = ALLOWED_ORIGINS.includes(origin) || /^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(origin || "");
  return {
    "Access-Control-Allow-Origin": ok ? origin : ALLOWED_ORIGINS[0],
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Access-Control-Max-Age": "86400",
    Vary: "Origin",
  };
}

function reply(body, status, origin) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", ...cors(origin) },
  });
}

function sameText(a, b) {
  if (typeof a !== "string" || typeof b !== "string" || a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}

function vietnamNow() {
  const f = new Intl.DateTimeFormat("ko-KR", {
    timeZone: "Asia/Ho_Chi_Minh",
    year: "numeric", month: "long", day: "numeric", weekday: "short",
    hour: "2-digit", minute: "2-digit", hour12: false,
  });
  return f.format(new Date());
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(origin) });
    if (request.method !== "POST") return reply({ error: "not_found" }, 404, origin);
    if (!ALLOWED_ORIGINS.includes(origin) && !/^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(origin)) {
      return reply({ error: "origin" }, 403, origin);
    }

    let body;
    try { body = await request.json(); } catch { return reply({ error: "bad_request" }, 400, origin); }

    if (!env.FAMILY_CODE || !sameText(String(body.code || "").trim(), env.FAMILY_CODE.trim())) {
      return reply({ error: "code" }, 401, origin);
    }

    const msgs = Array.isArray(body.messages) ? body.messages.slice(-MAX_TURNS) : [];
    while (msgs.length && msgs[0].role !== "user") msgs.shift();
    const valid = msgs.length > 0 && msgs.every((m, i) =>
      m && m.role === (i % 2 === 0 ? "user" : "assistant") &&
      typeof m.content === "string" && m.content.trim() && m.content.length <= (m.role === "user" ? MAX_CHARS : 4000));
    if (!valid || msgs[msgs.length - 1].role !== "user") return reply({ error: "bad_request" }, 400, origin);

    // 바뀌는 값(현재 시각)은 캐시되는 앞부분(system) 뒤, 마지막 질문에만 붙인다.
    const last = msgs[msgs.length - 1];
    const messages = [
      ...msgs.slice(0, -1).map((m) => ({ role: m.role, content: m.content })),
      { role: "user", content: `(지금 베트남 시각: ${vietnamNow()})\n${last.content.trim()}` },
    ];

    const client = new Anthropic({ apiKey: env.ANTHROPIC_API_KEY, maxRetries: 2 });
    try {
      const res = await client.beta.messages.create({
        model: "claude-opus-5-5",
        max_tokens: 4000,
        output_config: { effort: "low" },
        betas: ["server-side-fallback-2026-07-01"],
        fallbacks: "default",
        system: [{
          type: "text",
          text: `${INSTRUCTIONS}\n\n<guide>\n${KNOWLEDGE}\n</guide>`,
          cache_control: { type: "ephemeral", ttl: "1h" },
        }],
        messages,
      });
      if (res.stop_reason === "refusal") {
        return reply({ answer: "이 질문에는 답하기 어려워요. 다른 질문을 해 주세요." }, 200, origin);
      }
      const answer = res.content.filter((b) => b.type === "text").map((b) => b.text).join("").trim();
      return reply({ answer: answer || "답을 만들지 못했어요. 다시 물어봐 주세요." }, 200, origin);
    } catch (e) {
      console.error("anthropic", e?.status, e?.message);
      return reply({ error: "upstream" }, 502, origin);
    }
  },
};
