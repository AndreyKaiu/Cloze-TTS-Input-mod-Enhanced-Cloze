from typing import Any, Tuple

import aqt
import json
import time
from aqt import gui_hooks, mw
from aqt.previewer import Previewer

command_prefix = "AnkiJS2."

def on_webview_did_receive_js_message(
    handled: Tuple[bool, Any], message: str, context: Any
):
    if message.startswith(command_prefix):
        # print("[AnkiJS2] RAW message:", repr(message))
        # print("[AnkiJS2] context type:", type(context).__name__)
        card = None
        if isinstance(context, aqt.reviewer.Reviewer):
            card = mw.reviewer.card
            # print("[AnkiJS2] context is Reviewer, card =", card)
        elif isinstance(context, aqt.previewer.Previewer):
            card = context.card()
            # print("[AnkiJS2] context is Previewer, card =", card)
        else:
            # print("[AnkiJS2] context is NEITHER Reviewer NOR Previewer")
            pass

        if card is not None:   
            ret = None
            try:
                new, lrn, rev = mw.col.sched.counts(card)
                cmd = message[len(command_prefix) :].strip()
                # print("[AnkiJS2] cmd =", repr(cmd))
                ret = None
                if cmd == "ankiGetNewCardCount()":
                    ret = new

                elif cmd == "ankiGetLrnCardCount()":
                    ret = lrn

                elif cmd == "ankiGetRevCardCount()":
                    ret = rev

                elif cmd == "ankiGetCardMark()":
                    ret = card.note().hasTag("marked")

                elif cmd == "ankiGetCardFlag()":
                    ret = card.userFlag()

                elif cmd == "ankiGetCardId()":
                    ret = card.id

                elif cmd == "ankiGetCardNid()":
                    ret = card.nid

                elif cmd == "ankiGetCardDid()":
                    ret = card.did

                elif cmd == "ankiGetCardMod()":
                    ret = card.mod

                elif cmd == "ankiGetCardType()":
                    ret = card.type

                elif cmd == "ankiGetCardQueue()":
                    ret = card.queue

                elif cmd == "ankiGetCardLeft()":
                    ret = card.left

                elif cmd == "ankiGetCardDue()":
                    ret = card.due

                elif cmd == "ankiGetCardInterval()":
                    ret = card.ivl

                elif cmd == "ankiGetCardFactor()":
                    ret = card.factor

                elif cmd == "ankiGetCardReps()":
                    ret = card.reps

                elif cmd == "ankiGetCardLapses()":
                    ret = card.lapses

                elif cmd == "ankiGetCardODue()":
                    ret = card.odue

                elif cmd == "ankiGetCardODid()":
                    ret = card.odid

                elif cmd == "ankiGetNextTime1()":
                    ret = mw.col.sched.nextIvlStr(card, 1, True) or "&nbsp;"

                elif cmd == "ankiGetNextTime2()":
                    ret = mw.col.sched.nextIvlStr(card, 2, True) or "&nbsp;"

                elif cmd == "ankiGetNextTime3()":
                    ret = mw.col.sched.nextIvlStr(card, 3, True) or "&nbsp;"

                elif cmd == "ankiGetNextTime4()":
                    ret = mw.col.sched.nextIvlStr(card, 4, True) or "&nbsp;"
                
                elif cmd == "ankiGetNoteTags()":
                    # print("[AnkiJS2] MATCHED ankiGetNoteTags")                    
                    ret = json.dumps(card.note().tags)
                    # print("[AnkiJS2] ret =", ret, "type =", type(ret))

                elif cmd.startswith("ankiSetNoteTags(") and cmd.endswith(")"):
                    raw = cmd[len("ankiSetNoteTags("):-1]
                    try:
                        tags = json.loads(raw)
                        if not isinstance(tags, list):
                            raise ValueError("tags must be a list")
                    except Exception as e:
                        ret = repr(e)
                    else:
                        cleaned = []
                        for t in tags:
                            t = str(t).strip()
                            t = t.replace(" ", "_").replace("\u3000", "_")
                            if t:
                                cleaned.append(t)
                        note = card.note()
                        note.tags = cleaned
                        note.flush()
                        mw.col.update_note(note)
                        ret = note.tags
                
                elif cmd.startswith("ankiSetFlag(") and cmd.endswith(")"):
                    raw = cmd[len("ankiSetFlag("):-1].strip()
                    flag_map = {
                        "none": 0, "": 0,
                        "red": 1, "1": 1,
                        "orange": 2, "2": 2,
                        "green": 3, "3": 3,
                        "blue": 4, "4": 4,
                        "pink": 5, "5": 5,
                        "turquoise": 6, "6": 6,
                        "purple": 7, "7": 7,
                    }
                    
                    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in ("'", '"'):
                        raw = raw[1:-1]
                    
                    raw_lower = raw.lower()
                    if raw_lower in flag_map:
                        n = flag_map[raw_lower]
                    else:
                        try:
                            n = int(raw)
                        except ValueError:
                            n = 0
                    
                    card.setUserFlag(n)
                    mw.col.update_card(card)
                    ret = card.userFlag()

                elif cmd.startswith("ankiToggleFlag(") and cmd.endswith(")"):
                    try:
                        n = int(cmd[len("ankiToggleFlag("):-1])
                    except ValueError:
                        n = 0
                    cur = card.userFlag()
                    card.setUserFlag(0 if cur == n else n)
                    # print("ankiToggleFlag() cur=", cur)
                    mw.col.update_card(card)
                    ret = card.userFlag()

            except Exception as e:
                # print("[AnkiJS2] EXCEPTION:", repr(e))
                ret = repr(e)
            
            # print("[AnkiJS2] returning (True,", ret, ")")
            return (True, ret)
                
        elif isinstance(context, aqt.previewer.Previewer):  
            pass
        else:
            # print("[AnkiJS2] card is None, returning handled")
            pass
    return handled


    

gui_hooks.webview_did_receive_js_message.append(on_webview_did_receive_js_message)
