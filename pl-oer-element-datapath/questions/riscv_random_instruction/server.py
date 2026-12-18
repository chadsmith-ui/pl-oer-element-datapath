import random

R_TYPE = ["add", "sub", "and", "or", "xor", "slt"]
I_TYPE = ["addi", "andi", "ori", "xori", "slti"]
LOADS = ["lw", "lh", "lb"]
STORES = ["sw", "sh", "sb"]
BRANCHES = ["beq", "bne", "blt", "bge"]

# Every control-signal wire is a thick wire in this question.
CONTROL_WIRES = ["pcsel__pcmux_sel", "regwen__reg_wen", "immsel__immgen", "brun__brcomp", "brcomp_breq__ctrl",
                 "brcomp_brlt__ctrl", "bsel__bmux_sel", "asel__amux_sel", "alusel__alu", "memrw__dmem", "wbsel__wbmux_sel"]
# y = 4 possible box places (always defined for every instruction); each variant turns on x of them.
BOX_PLACES = ["pcsel__pcmux_sel", "regwen__reg_wen", "bsel__bmux_sel", "memrw__dmem"]
# Pixel position of each place on the 1000px-wide RISC-V diagram (pl-location left/top), and the control-signal value each
# instruction needs there. pl-integer-input has no access to the diagram pack, so the correct values live here.
POS = {"pcsel__pcmux_sel": [79, 299], "regwen__reg_wen": [333, 392], "bsel__bmux_sel": [691, 286], "memrw__dmem": [825, 407]}
SHORT = {"pcsel__pcmux_sel": "pcsel", "regwen__reg_wen": "regwen", "bsel__bmux_sel": "bsel", "memrw__dmem": "memrw"}
CTL = {"add": {"pcsel": 0, "regwen": 1, "bsel": 0, "memrw": 0}, "sub": {"pcsel": 0, "regwen": 1, "bsel": 0, "memrw": 0}, "and": {"pcsel": 0, "regwen": 1, "bsel": 0, "memrw": 0}, "or": {"pcsel": 0, "regwen": 1, "bsel": 0, "memrw": 0}, "xor": {"pcsel": 0, "regwen": 1, "bsel": 0, "memrw": 0}, "sll": {"pcsel": 0, "regwen": 1, "bsel": 0, "memrw": 0}, "srl": {"pcsel": 0, "regwen": 1, "bsel": 0, "memrw": 0}, "sra": {"pcsel": 0, "regwen": 1, "bsel": 0, "memrw": 0}, "slt": {"pcsel": 0, "regwen": 1, "bsel": 0, "memrw": 0}, "sltu": {"pcsel": 0, "regwen": 1, "bsel": 0, "memrw": 0}, "mul": {"pcsel": 0, "regwen": 1, "bsel": 0, "memrw": 0}, "addi": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "andi": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "ori": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "xori": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "slli": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "srli": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "srai": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "slti": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "sltiu": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "lb": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "lbu": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "lh": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "lhu": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "lw": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "sb": {"pcsel": 0, "regwen": 0, "bsel": 1, "memrw": 1}, "sh": {"pcsel": 0, "regwen": 0, "bsel": 1, "memrw": 1}, "sw": {"pcsel": 0, "regwen": 0, "bsel": 1, "memrw": 1}, "beq:taken": {"pcsel": 1, "regwen": 0, "bsel": 1, "memrw": 0}, "beq:not_taken": {"pcsel": 0, "regwen": 0, "bsel": 1, "memrw": 0}, "bne:taken": {"pcsel": 1, "regwen": 0, "bsel": 1, "memrw": 0}, "bne:not_taken": {"pcsel": 0, "regwen": 0, "bsel": 1, "memrw": 0}, "blt:taken": {"pcsel": 1, "regwen": 0, "bsel": 1, "memrw": 0}, "blt:not_taken": {"pcsel": 0, "regwen": 0, "bsel": 1, "memrw": 0}, "bltu:taken": {"pcsel": 1, "regwen": 0, "bsel": 1, "memrw": 0}, "bltu:not_taken": {"pcsel": 0, "regwen": 0, "bsel": 1, "memrw": 0}, "bge:taken": {"pcsel": 1, "regwen": 0, "bsel": 1, "memrw": 0}, "bge:not_taken": {"pcsel": 0, "regwen": 0, "bsel": 1, "memrw": 0}, "bgeu:taken": {"pcsel": 1, "regwen": 0, "bsel": 1, "memrw": 0}, "bgeu:not_taken": {"pcsel": 0, "regwen": 0, "bsel": 1, "memrw": 0}, "jal": {"pcsel": 1, "regwen": 1, "bsel": 1, "memrw": 0}, "jalr": {"pcsel": 1, "regwen": 1, "bsel": 1, "memrw": 0}, "lui": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}, "auipc": {"pcsel": 0, "regwen": 1, "bsel": 1, "memrw": 0}}



def generate(data):
    reg = lambda: "x%d" % random.randint(1, 31)
    kind = random.choice(["r", "i", "load", "store", "branch", "lui", "auipc", "jal", "jalr"])
    taken = ""
    if kind == "r":
        instr = "%s %s, %s, %s" % (random.choice(R_TYPE), reg(), reg(), reg())
    elif kind == "i":
        instr = "%s %s, %s, %d" % (random.choice(I_TYPE), reg(), reg(), random.randint(-64, 64))
    elif kind == "load":
        instr = "%s %s, %d(%s)" % (random.choice(LOADS), reg(), 4 * random.randint(0, 16), reg())
    elif kind == "store":
        instr = "%s %s, %d(%s)" % (random.choice(STORES), reg(), 4 * random.randint(0, 16), reg())
    elif kind == "branch":
        instr = "%s %s, %s, label" % (random.choice(BRANCHES), reg(), reg())
        taken = random.choice(["true", "false"])
    elif kind == "lui" or kind == "auipc":
        instr = "%s %s, 0x%x" % (kind, reg(), random.randint(1, 0xFFFFF))
    elif kind == "jal":
        instr = "jal %s, label" % random.choice(["x1", reg()])
    else:
        instr = "jalr %s, %d(%s)" % (random.choice(["x1", reg()]), 4 * random.randint(0, 8), reg())
    data["params"]["instr"] = instr
    data["params"]["taken"] = taken
    data["params"]["branch_note"] = ("Assume the branch is taken." if taken == "true" else "Assume the branch is not taken.") if taken else ""
    data["params"]["wires"] = [{"name": w} for w in CONTROL_WIRES]
    # x boxes out of y places
    chosen = random.sample(BOX_PLACES, random.randint(1, 3))
    key = instr.split()[0] + (":taken" if taken == "true" else ":not_taken") if taken else instr.split()[0]
    data["params"]["boxes"] = [{"loc": w, "left": POS[w][0], "top": POS[w][1], "answer": str(CTL[key][SHORT[w]])}
                               for w in BOX_PLACES if w in chosen]
