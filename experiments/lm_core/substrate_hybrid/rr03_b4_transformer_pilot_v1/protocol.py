"""Public language interface, with no evaluator, arm identity or history."""
from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1 import schema as S
from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1.semantics import validate_command

EOS = 151645
MAX_NEW_TOKENS = 96
MAX_TOTAL_TOKENS = 2048
MODEL_CALLS = 124
SYSTEM = """Translate the current dispatch message into one JSON value. Do not answer
questions from your knowledge. Return a memory operation, not the remembered
fact. Use only names in the supplied public schema. Output JSON only, without
Markdown or explanation. If the message is ambiguous, output null.

Operations:
["put", subject, relation, object, value] records a new fact.
["get", expression] requests a value from memory.
["deliver", item, person] requests a delivery.
Relations: "at" for an entity's room, "open" for a directed passage, and
"restricted" for a room. The object is "" except for "open", where it is the
destination room. A value is a room name, true, false, null, or an expression.
["ref", entity, time] means that entity's remembered location. Time is null
for current, an integer for an absolute tick, or {"ago": n} for n ticks ago.
["not", expression] negates a Boolean expression, preserving unknown.
A correction is an ordinary new put, not a rewrite of old history. A copied
reference is evaluated from memory at observation time, not later at query time.

Examples (illustrative names, not facts or names for this message):
"Ada moved to studio." -> ["put","ada","at","","studio"]
"Put the urn where Ben was 3 ticks ago." -> ["put","urn","at","",["ref","ben",{"ago":3}]]
"Where was Ada at tick 7?" -> ["get",["ref","ada",7]]
"The passage from hall to studio is closed." -> ["put","hall","open","studio",false]
"Studio is not restricted." -> ["put","studio","restricted","",false]
"Bring the urn to Ada." -> ["deliver","urn","ada"]
"Where is the urn?" -> ["get",["ref","urn",null]]"""


def context(text, now, schema):
    if type(text) is not str or len(text.encode("utf-8")) > 4096:
        raise ValueError("bounded current text")
    S.integer(now)
    public = S.Schema.from_wire(schema)
    return {"text": text, "now": now, "schema": public.wire()}


def messages(raw):
    S.fields(raw, ("text", "now", "schema"))
    payload = context(raw["text"], raw["now"], raw["schema"])
    return [{"role": "system", "content": SYSTEM},
            {"role": "user", "content": S.canonical(payload).decode("ascii")}]


def prepare(tokenizer, raw, template):
    chat = messages(raw)
    if (tokenizer.chat_template != template or tokenizer.eos_token_id != EOS
            or tokenizer.bos_token_id is not None):
        raise ValueError("qualified tokenizer/template changed")
    rendered = tokenizer.apply_chat_template(chat, tokenize=False, add_generation_prompt=True)
    expected = "".join("<|im_start|>" + m["role"] + "\n" + m["content"] +
                       "<|im_end|>\n" for m in chat) + "<|im_start|>assistant\n"
    ids = tokenizer.apply_chat_template(chat, tokenize=True, add_generation_prompt=True,
                                        return_dict=False)
    if (rendered != expected or ids != tokenizer.encode(expected, add_special_tokens=False)
            or type(ids) is not list or not ids
            or any(type(i) is not int or not 0 <= i < 2**31 for i in ids)
            or len(ids) + MAX_NEW_TOKENS > MAX_TOTAL_TOKENS):
        raise ValueError("native prompt/token/length boundary")
    return rendered, ids


def expression(raw, now, schema, depth=0):
    if depth > 8:
        raise ValueError("expression depth")
    if raw is None or type(raw) is bool:
        return {"lit": raw}
    if type(raw) is str:
        if raw not in schema.rooms + schema.people + schema.items:
            raise ValueError("literal outside public vocabulary")
        return {"lit": raw}
    if type(raw) is not list or not raw:
        raise ValueError("expression shape")
    if len(raw) == 2 and raw[0] == "not":
        inner = expression(raw[1], now, schema, depth + 1)
        # Pure constant folding, not a memory read or gold-assisted repair.
        if "lit" in inner:
            value = inner["lit"]
            if value is not None and type(value) is not bool:
                raise ValueError("negation requires Boolean/unknown")
            return {"lit": None if value is None else not value}
        # This compact grammar exposes location references only, never a
        # predicate-valued reference. Reject before a learner subprocess rather
        # than turning malformed language into a worker/infrastructure failure.
        raise ValueError("negation requires a Boolean expression")
    if len(raw) == 3 and raw[0] == "ref":
        entity, at = raw[1:]
        if type(entity) is not str or entity not in schema.people + schema.items:
            raise ValueError("reference entity")
        if type(at) is dict:
            S.fields(at, ("ago",))
            S.integer(at["ago"])
            at = now - at["ago"]
            if at < 0:
                raise ValueError("reference before time zero")
        elif at is not None:
            S.integer(at)
        if at is not None and at > now:
            raise ValueError("future reference")
        return {"ref": {"key": S.Key(entity, "at").wire(), "at": at}}
    raise ValueError("unknown expression")


def compile_value(raw, now, schema):
    S.integer(now)
    if type(schema) is not S.Schema:
        raise ValueError("public schema type")
    if raw is None:
        return None
    if type(raw) is not list or not raw:
        raise ValueError("operation shape")
    if raw[0] == "put" and len(raw) == 5:
        _, subject, relation, obj, value = raw
        key = S.Key(subject, relation, obj)
        schema.index(key)
        result = {"op": "observe", "time": now, "key": key.wire(),
                  "value": expression(value, now, schema)}
        if "lit" in result["value"]:
            schema.encode(key, result["value"]["lit"])
        elif key.relation != "at":
            raise ValueError("location reference cannot supply a predicate")
    elif raw[0] == "get" and len(raw) == 2:
        result = {"op": "query", "time": now,
                  "value": expression(raw[1], now, schema)}
    elif raw[0] == "deliver" and len(raw) == 3:
        if raw[1] not in schema.items or raw[2] not in schema.people:
            raise ValueError("delivery roles")
        return {"item": {"lit": raw[1]}, "recipient": {"lit": raw[2]}}
    else:
        raise ValueError("unknown operation")
    validate_command(result)
    return result


def parse_answer(text, now, schema):
    if type(text) is not str:
        raise ValueError("answer text type")
    # loads rejects duplicate fields, non-finite values, and trailing prose.
    return compile_value(S.loads(text.encode("ascii"), 8192), now, schema)
