from .ankiaddonconfig import ConfigManager, ConfigWindow
from .localization.lang import q

conf = ConfigManager()


def setup_config():
    conf.use_custom_window()
    conf.on_window_open(_on_config_window_open)
    conf.add_config_tab(_general_tab)


def _on_config_window_open(conf_window: ConfigWindow) -> None:
    """Ankiaddonconfig is used here in a non-standard way for configuring the note type options.
    The options don't really need to be saved in the config and they are overwritten with the values on the model when
    the config window is opened.
    """
    from .model import (
        config_values_from_model,
        add_or_update_model,
        update_model_options_with_config_values,
    )

    # Create the model if it doesn't exist
    add_or_update_model()

    # Load the config values from the model
    d = config_values_from_model()
    for key in d:
        conf.set(key, d[key])

    # Update the model when the config is saved
    conf_window.execute_on_save(update_model_options_with_config_values)


def _general_tab(conf_window: ConfigWindow) -> None:
    tab = conf_window.add_tab(q("q_General"))
    
    
    tab.space(5)    
    tab.text(q("q_Border_Actions"), bold=True)
    tab.hseparator()
    tab.checkbox("swapLeftAndRightBorderActions", q("q_swapLeftAndRightBorderActions"))
    
    
    tab.space(5)    
    tab.text(q("q_Cloze_Style"), bold=True)
    tab.hseparator()
    tab.checkbox("underlineRevealedPseudoClozes", q("q_underlineRevealedPseudoClozes"))
    tab.checkbox("underlineRevealedGenuineClozes", q("q_underlineRevealedGenuineClozes"))
    
    tab.space(5)    
    tab.text(q("q_Cloze_Behavior"), bold=True)
    tab.hseparator()
    tab.checkbox("showHintsForPseudoClozes", q("q_showHintsForPseudoClozes"))
    tab.checkbox("revealPseudoClozesByDefault", q("q_revealPseudoClozesByDefault"))

    tab.space(5)
    tab.text(q("q_Auto_Scroll_to_relevant_cloze"), bold=True)
    tab.hseparator()
    tab.checkbox("scrollToClozeOnToggle", q("q_scrollToClozeOnToggle"))
    tab.checkbox("animateScroll", q("q_animateScroll"))

    tab.stretch()
    
    tabS = conf_window.add_tab(q("q_Shortcut"))
    tabS.space(5)    
    tabS.text(q("q_Shorcuts"), bold=True)
    tabS.hseparator()
    tabS.shortcut_input(
        "revealNextGenuineClozeShortcut", q("q_revealNextGenuineClozeShortcut")
    )
    tabS.shortcut_input(
        "revealAllGenuineClozesShortcut", q("q_revealAllGenuineClozesShortcut"
    ))
    tabS.shortcut_input(
        "revealNextPseudoClozeShortcut", q("q_revealNextPseudoClozeShortcut"
    ))
    tabS.shortcut_input(
        "revealAllPseudoClozesShortcut", q("q_revealAllPseudoClozesShortcut"
    ))
    tabS.stretch()
    
    
    tabMod = conf_window.add_tab(q("q_add_mod"))
    
    tabMod.space(5)
    tabMod.text_input(
        "googleTranslateIntoLanguage", q("q_googleTranslateIntoLanguage")
    )
    tabMod.checkbox("ttsSoundEnable", q("q_voice_over_using_tts")) # "Enable voice-over using TTS")
    tabMod.checkbox("inputEnable", q("q_text_input_field")) # "Allow text input field")
    tabMod.checkbox("floatingPanelEnable", q("q_floating_panel")) # "Allow floating panel when selecting text")
    tabMod.checkbox("ttsSoundBefore", q("q_play_when_hidden")) # "Play when hidden []")    
    tabMod.checkbox("ttsStartFromEnd", q("q_playback_mode")) # "Playback mode: reverse and repeat")
    tabMod.checkbox("showOnceEnable", q("q_show_once")) # "Show once and do not hide again")
    tabMod.checkbox("animateShowClozes", q("q_animation_upon_opening")) # "Animation upon opening []")
    
    tabMod.stretch()


    tabAI = conf_window.add_tab(q("q_add_AI"))        
    tabAI.space(5)
      
    tabAI.text(q("q_do_not_remove_parameters"), bold=True)
    tabAI.hseparator()

    tabAI.text_input("aiUserLanguage", q("q_aiUserLanguage"), description_Top=True)
    tabAI.text_input("aiUserLearningLanguage", q("q_aiUserLearningLanguage"), description_Top=True)
    tabAI.multiline_text_input("aiTask1", q("q_aiTask1"), height=80)
    tabAI.text_input("aiTranslated", q("q_aiTranslated"), description_Top=True)
    tabAI.multiline_text_input("aiTask2", q("q_aiTask2"))

    tabAI.stretch()
    
    
    tabA = conf_window.add_tab(q("q_About"))
    txtAuthors = q("q_txtAuthors")
    # update for new versions and in the file "Cloze_TTS_Input_Front_Side.html"
    txtAuthors = txtAuthors.replace("1.17", "1.17") 
    txtAuthors = txtAuthors.replace("2026-11-21", "2026-11-28")
    tabA.text(txtAuthors, bold=False, html=True, multiline=True)
    
    tabA.stretch()
    
    
