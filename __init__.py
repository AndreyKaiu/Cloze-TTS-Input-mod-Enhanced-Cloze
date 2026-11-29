# flake8: noqa: E402
from aqt.gui_hooks import profile_did_open

from .compat import add_compatibility_aliases
from .config import setup_config
from .editor import setup_editor
from .setup_jquery import setup_maybe_add_jquery_to_media_folder
from .menu import setup_enhanced_cloze_menu
from .model import setup_maybe_update_model_on_startup
from .patches import setup_prevent_warnings_about_clozes
from . import AnkiJS2 # API JavaScript

import anki.lang
from aqt import mw
from .localization.lang import set_lang
from aqt.utils import (tooltip) 

from .localization.lang import q

config = mw.addonManager.getConfig(__name__)
lng = config.get("Language", "")

if lng == "":
    current_language = anki.lang.current_lang #en, pr-BR, en-GB, ru and the like
    sl = set_lang(current_language)    
    if not sl:
        text = f"""ERROR Cloze TTS-Input mod Enhanced Cloze! {q("q_The_file")} '{current_language+".lng"}' {q("q_was_not_found")}"""
        print(text)
        sl = set_lang("en")        
        if not sl:            
            tooltip(text)         
else:
    sl = set_lang(lng)
    if not sl:
        sl = set_lang("en")
        text = f"""ERROR Cloze TTS-Input mod Enhanced Cloze! {q("q_The_file")} '{lng+".lng"}' {q("q_was_not_found")}"""
        tooltip(text)

profile_did_open.append(add_compatibility_aliases)

setup_config()
setup_maybe_add_jquery_to_media_folder()
setup_maybe_update_model_on_startup()
setup_editor()
setup_enhanced_cloze_menu()
setup_prevent_warnings_about_clozes()
