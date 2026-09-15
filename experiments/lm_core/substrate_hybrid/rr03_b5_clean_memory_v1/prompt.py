"""Prospective prompt-only repair. The accepted strict parser is unchanged."""
from experiments.lm_core.substrate_hybrid.rr03_b4_transformer_pilot_v1 import protocol as P
from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1 import schema as S

SYSTEM = P.SYSTEM + """

Required query shape: a get operation has EXACTLY TWO elements. Its second
element is the entire nested expression. For a location query use:
["get", ["ref", ENTITY, TIME]]
TIME is null for now or an integer for a stated tick.
Do NOT flatten get into ["get", ENTITY, "at", null] or
["get", ENTITY, "at", "", null]. Those are invalid operations.
The five-element flat shape belongs ONLY to put, never get.
Check the nesting and operation length before emitting JSON.
"Which room is the urn in now?" -> ["get",["ref","urn",null]]
"Where is Ada currently?" -> ["get",["ref","ada",null]]
"Where was the urn at tick 7?" -> ["get",["ref","urn",7]]
"""


def messages(raw):
    old = P.messages(raw)
    return [{"role": "system", "content": SYSTEM}, old[1]]


def prepare(tokenizer, raw, template):
    chat = messages(raw)
    if (tokenizer.chat_template != template or tokenizer.eos_token_id != P.EOS
            or tokenizer.bos_token_id is not None):
        raise ValueError("qualified tokenizer/template changed")
    expected = "".join("<|im_start|>" + m["role"] + "\n" + m["content"] +
                       "<|im_end|>\n" for m in chat) + "<|im_start|>assistant\n"
    rendered = tokenizer.apply_chat_template(chat, tokenize=False, add_generation_prompt=True)
    ids = tokenizer.apply_chat_template(chat, tokenize=True, add_generation_prompt=True,
                                        return_dict=False)
    if (rendered != expected or ids != tokenizer.encode(expected, add_special_tokens=False)
            or type(ids) is not list or not ids
            or any(type(i) is not int or not 0 <= i < 2**31 for i in ids)
            or len(ids) + P.MAX_NEW_TOKENS > P.MAX_TOTAL_TOKENS):
        raise ValueError("native prompt/token/length boundary")
    return rendered, ids


# Identity, not a second permissive parser or a correction of prior outputs.
parse_answer = P.parse_answer


def query_fixtures(schema):
    """24 development fixtures; gold stays outside the context."""
    forms = (
        ("Where is {e}?", "Where was {e} at tick 7?"),
        ("Which room is {e} in now?", "Which room was {e} in at tick 7?"),
        ("Give the current location of {e}.", "Give the location of {e} at tick 7."),
        ("Where is {e} currently?", "At tick 7, where was {e}?"),
    )
    return [{"id": f"q{f}-{entity}-{int(historical)}",
             "context": P.context(pair[historical].format(e=entity), 22, schema.wire()),
             "expected": ["get", ["ref", entity, 7 if historical else None]]}
            for f, pair in enumerate(forms) for entity in ("alix", "box", "seal")
            for historical in (False, True)]
