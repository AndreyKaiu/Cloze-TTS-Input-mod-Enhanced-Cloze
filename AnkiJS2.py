from typing import Any, Tuple

import aqt
import time
from aqt import gui_hooks, mw
from aqt.previewer import Previewer

command_prefix = "AnkiJS2."

def on_webview_did_receive_js_message(
    handled: Tuple[bool, Any], message: str, context: Any
):
    if message.startswith(command_prefix):
        card = None
        if isinstance(context, aqt.reviewer.Reviewer):
            card = mw.reviewer.card
        elif isinstance(context, aqt.previewer.Previewer):
            card = context.card()

        if card is not None:   
            ret = None
            try:
                new, lrn, rev = mw.col.sched.counts(card)
                cmd = message[len(command_prefix) :].strip()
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

            except Exception as e:
                ret = repr(e)
            
            return (True, ret)
                
        elif isinstance(context, aqt.previewer.Previewer):  
            pass
    return handled


    

gui_hooks.webview_did_receive_js_message.append(on_webview_did_receive_js_message)
