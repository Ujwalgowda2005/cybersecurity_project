def make_suggestions(result):
    tips = []
    if result["length"] < 15:
        tips.append("Try a longer passphrase; length is often more useful than complexity alone.")
    if result["common"]:
        tips.append("Avoid passwords that appear on common-password lists.")
    if result["sequential"]:
        tips.append("Avoid predictable sequences such as consecutive letters or numbers.")
    if result["repeated"]:
        tips.append("Avoid long runs of the same character.")
    if not result["uppercase"] or not result["lowercase"]:
        tips.append("Consider mixing uppercase and lowercase letters where it is natural.")
    if not result["numbers"] and not result["special"]:
        tips.append("Add variety if it helps you create a less predictable password.")
    if not tips:
        tips.append("Good progress. Keep this password unique and do not reuse it on other sites.")
    return tips
