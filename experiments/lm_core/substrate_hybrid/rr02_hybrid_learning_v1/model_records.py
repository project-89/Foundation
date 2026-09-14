"""Same qualified per-row syntax/numeric checks, without a fixed 74-row census."""
from experiments.lm_core.substrate_hybrid.rr02_qwen_qualification_v1.evaluator import fields, finite, counts, TOLERANCE
from experiments.lm_core.substrate_hybrid.rr02_qwen_qualification_v1 import protocol as P


def validate_row(row, context, *, enforce_reference=True):
    fields(row, "context prompt prompt_ids suffix_ids joint_ids scores reference margin action generation forward_counts")
    P.validate(row["context"])
    if row["context"] != context or row["prompt"] != P.prompt(context):
        raise ValueError("context or literal prompt drift")
    P.token_ids(row["prompt_ids"])
    if len(row["prompt_ids"]) + 8 > 256:
        raise ValueError("prompt exceeds generation cap")
    if type(row["suffix_ids"]) is not list or len(row["suffix_ids"]) != 2:
        raise ValueError("continuation census")
    for suffix in row["suffix_ids"]:
        P.token_ids(suffix)
    if row["suffix_ids"] != list(P.SUFFIX_IDS):
        raise ValueError("single-token continuation drift")
    if type(row["joint_ids"]) is not list or len(row["joint_ids"]) != 2:
        raise ValueError("joint token census")
    for joint in row["joint_ids"]:
        P.token_ids(joint)
    if row["joint_ids"] != [row["prompt_ids"] + s for s in P.SUFFIX_IDS]:
        raise ValueError("joint token mismatch")
    for key in ("scores", "reference"):
        if type(row[key]) is not list or len(row[key]) != 2:
            raise ValueError("score census")
        for value in row[key]:
            finite(value)
    if finite(row["margin"]) != row["scores"][1] - row["scores"][0]:
        raise ValueError("margin drift")
    if type(row["action"]) is not bool or row["action"] is not (row["scores"][1] > row["scores"][0]):
        raise ValueError("scoring/tie action drift")
    g = row["generation"]
    fields(g, "ids text answer_text action stop first_top5")
    P.token_ids(g["ids"])
    if len(g["ids"]) > 8 or P.EOS in g["ids"][:-1]:
        raise ValueError("generation token/EOS drift")
    if g["stop"] == "eos":
        if g["ids"][-1] != P.EOS:
            raise ValueError("false EOS claim")
    elif g["stop"] != "limit" or len(g["ids"]) != 8 or P.EOS in g["ids"]:
        raise ValueError("false generation cap claim")
    if type(g["text"]) is not str or g["action"] is not P.parse_answer(g["answer_text"]):
        raise ValueError("strict decoder/parser claim drift")
    top = g["first_top5"]
    if type(top) is not list or len(top) != 5:
        raise ValueError("top-five census")
    for token in top:
        fields(token, "id logp text")
        P.token_ids([token["id"]])
        finite(token["logp"])
        if type(token["text"]) is not str:
            raise ValueError("token text type")
    if len({t["id"] for t in top}) != 5 or [t["logp"] for t in top] != sorted((t["logp"] for t in top), reverse=True):
        raise ValueError("top-five identity/order")
    if g["ids"][0] not in {t["id"] for t in top if t["logp"] == top[0]["logp"]}:
        raise ValueError("first greedy token differs from top logit")
    counts(row["forward_counts"])
    if row["forward_counts"] != dict(full=2, reference=1, greedy=len(g["ids"])):
        raise ValueError("per-row forward census")
    if enforce_reference and max(abs(s-r) for s,r in zip(row["scores"], row["reference"])) > TOLERANCE:
        raise ValueError("scientific score/reference disagreement")
    return row


def primary(row):
    return row["generation"]["action"] if row["generation"]["stop"] == "eos" else None
