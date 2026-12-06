# -*- coding: utf-8 -*-
# License: GNU GPL, version 3 or later; http://www.gnu.org/licenses/gpl.html
# Copyright: Ankitects Pty Ltd and contributors
#            2017- LuZhe610
#            2019 Arthur Milchior
#            2019 Hyun Woo Park (phu54321@naver.com)
#            2021 Jakub Fidler
#            (for the included js see the top of these files)
# 2026 - kaiu: https://github.com/AndreyKaiu/Cloze-TTS-Input-mod-Enhanced-Cloze


from aqt import mw
from aqt.gui_hooks import main_window_did_init
from aqt.qt import QMenu
from aqt.utils import askUser, qconnect, tooltip

from .config import conf
from .constants import MODEL_NAME
from .model import add_or_update_model, enhanced_cloze
from .localization.lang import q


def setup_enhanced_cloze_menu() -> None:
    def on_main_window_did_init():
        menu: QMenu = mw.form.menuTools
        submenu = menu.addMenu("Cloze TTS-Input")
        add_config_action_to_menu(submenu)
        add_reset_notetype_action_to_menu(submenu)
        add_reset_css_action_to_menu(submenu)

    main_window_did_init.append(on_main_window_did_init)


def add_config_action_to_menu(menu: QMenu) -> None:
    action = menu.addAction(q("q_Config"))
    qconnect(action.triggered, conf.open_config)


def add_reset_notetype_action_to_menu(menu: QMenu) -> None:
    action = menu.addAction(q("q_Reset_Cloze_TTS_note_type"))

    def on_triggered():
        if not askUser(
            q("q_askUser_Reset_Cloze_TTS_note_type"),
        ):
            return

        current_model = mw.col.models.by_name(MODEL_NAME)
        if not current_model:
            add_or_update_model()
            return

        default_model = enhanced_cloze()
        default_model["id"] = current_model["id"]
        default_model["usn"] = -1  # triggers full sync
        mw.col.models.update_dict(default_model)
        tooltip(q("q_tooltip_Reset_Cloze_TTS_note_type"))

    qconnect(action.triggered, on_triggered)


def add_reset_css_action_to_menu(menu: QMenu) -> None:
    action = menu.addAction(q("q_Reset_Cloze_TTS_note_type_styling"))

    def on_triggered() -> None:
        if not askUser(
            q("q_askUser_Reset_Cloze_TTS_note_type_styling"),
        ):
            return

        current_model = mw.col.models.by_name(MODEL_NAME)
        if not current_model:
            add_or_update_model()
            return

        current_model["css"] = enhanced_cloze()["css"]
        mw.col.models.update_dict(current_model)
        tooltip(q("q_tooltip_Reset_Cloze_TTS_note_type_styling"))

    qconnect(action.triggered, on_triggered)
